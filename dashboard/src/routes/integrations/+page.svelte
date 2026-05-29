<script lang="ts">
  import { browser } from "$app/environment";
  import { fade } from "svelte/transition";
  import HeaderNav from "$lib/components/HeaderNav.svelte";
  import IntegrationCard from "$lib/components/IntegrationCard.svelte";
  import { addToast } from "$lib/stores/toast.svelte";
  import { instances, refreshState, runners } from "$lib/stores/app.svelte";
  import { onMount } from "svelte";

  const browserApiUrl = browser
    ? window.location.origin.replace("localhost", "127.0.0.1")
    : "http://127.0.0.1:52415";

  let networkOrigins = $state<string[]>([]);
  const apiUrl = $derived(networkOrigins[0] || browserApiUrl);
  const instancesData = $derived(instances());
  const runnersData = $derived(runners());

  type LlamaCppStatus = {
    llama_server_path?: string | null;
    llama_cli_path?: string | null;
    rpc_server_path?: string | null;
    rpc_running: boolean;
    rpc_endpoint?: string | null;
    rpc_cache_enabled: boolean;
    error?: string | null;
    apt_available: boolean;
    install_command: string;
    rpc_install_command: string;
  };

  type LlamaCppCommandResponse = {
    ok: boolean;
    message: string;
    command?: string[];
    manual_command: string;
    return_code?: number | null;
    stdout: string;
    stderr: string;
    status?: LlamaCppStatus | null;
  };

  let modelCapabilities = $state<Record<string, string[]>>({});
  let modelContextLengths = $state<Record<string, number>>({});
  let modelReasoningDialects = $state<Record<string, string>>({});
  let llamaStatus = $state<LlamaCppStatus | null>(null);
  let llamaAction = $state<LlamaCppCommandResponse | null>(null);
  let llamaBusy = $state(false);

  const runningModels = $derived.by(() => {
    const models: string[] = [];
    for (const [, wrapper] of Object.entries(instancesData)) {
      if (wrapper && typeof wrapper === "object") {
        const values = Object.values(wrapper as Record<string, unknown>);
        if (values.length > 0) {
          const instance = values[0];
          if (instance && typeof instance === "object") {
            const inst = instance as {
              shardAssignments?: { modelId?: string };
            };
            const modelId = inst.shardAssignments?.modelId;
            if (modelId && !models.includes(modelId)) {
              models.push(modelId);
            }
          }
        }
      }
    }
    return models;
  });

  const backendStatuses = $derived.by(() => {
    const statuses: {
      modelId: string;
      backend: string;
      mode: string;
      coordinator: string;
      rpcWorkers: number;
      llamaServerPort?: number;
      ready: boolean;
    }[] = [];
    const runnerReady = Object.values(runnersData).some(
      (runner) =>
        runner &&
        typeof runner === "object" &&
        Object.prototype.hasOwnProperty.call(runner, "RunnerReady"),
    );
    for (const [, wrapper] of Object.entries(instancesData)) {
      if (!wrapper || typeof wrapper !== "object") continue;
      const entries = Object.entries(wrapper as Record<string, unknown>);
      if (entries.length === 0) continue;
      const [kind, raw] = entries[0];
      if (!raw || typeof raw !== "object") continue;
      const inst = raw as {
        shardAssignments?: { modelId?: string };
        backend?: string;
        coordinatorNodeId?: string;
        rpcEndpoints?: Record<string, unknown>;
        llamaServerPort?: number;
      };
      const rpcWorkers = Object.keys(inst.rpcEndpoints || {}).length;
      statuses.push({
        modelId: inst.shardAssignments?.modelId || "unknown",
        backend: inst.backend || (kind.includes("LlamaCpp") ? "llama_cpp" : "mlx"),
        mode: rpcWorkers > 0 ? "RPC distributed" : "Single device",
        coordinator: inst.coordinatorNodeId || "local",
        rpcWorkers,
        llamaServerPort: inst.llamaServerPort,
        ready: runnerReady,
      });
    }
    return statuses;
  });

  const openAiBaseUrl = $derived(`${apiUrl}/v1`);
  const chatCompletionsUrl = $derived(`${apiUrl}/v1/chat/completions`);
  const modelsUrl = $derived(`${apiUrl}/v1/models`);
  const selectedExternalModel = $derived(runningModels[0] || "your-model-id");
  const exampleCurl = $derived(
    [
      `curl ${chatCompletionsUrl} \\`,
      `  -H "Content-Type: application/json" \\`,
      `  -d '{"model":"${selectedExternalModel}","messages":[{"role":"user","content":"Say OK"}],"stream":false}'`,
    ].join("\n"),
  );

  async function copyValue(value: string, label: string) {
    await navigator.clipboard.writeText(value);
    addToast({ type: "success", message: `Copied ${label}` });
  }

  async function refreshLlamaStatus() {
    try {
      const response = await fetch("/llama-cpp/status");
      if (!response.ok) throw new Error(`status ${response.status}`);
      llamaStatus = (await response.json()) as LlamaCppStatus;
    } catch (error) {
      addToast({
        type: "error",
        message:
          error instanceof Error
            ? `Failed to load llama.cpp status: ${error.message}`
            : "Failed to load llama.cpp status",
      });
    }
  }

  async function runLlamaAction(path: string, label: string) {
    llamaBusy = true;
    try {
      const response = await fetch(path, { method: "POST" });
      const data = (await response.json()) as LlamaCppCommandResponse;
      llamaAction = data;
      if (data.status) llamaStatus = data.status;
      addToast({ type: data.ok ? "success" : "error", message: data.message });
      await refreshLlamaStatus();
    } catch (error) {
      addToast({
        type: "error",
        message:
          error instanceof Error ? `${label} failed: ${error.message}` : `${label} failed`,
      });
    } finally {
      llamaBusy = false;
    }
  }

  function estimateParamSize(modelId: string): number {
    const match = modelId.match(/(\d+(?:\.\d+)?)[Bb]/);
    return match ? parseFloat(match[1]) : 0;
  }

  const modelsBySize = $derived(
    [...runningModels].sort(
      (a, b) => estimateParamSize(b) - estimateParamSize(a),
    ),
  );

  const defaultTiers = $derived.by(() => {
    const n = modelsBySize.length;
    if (n === 0)
      return {
        opus: "your-model-id",
        sonnet: "your-model-id",
        haiku: "your-model-id",
      };
    if (n === 1)
      return {
        opus: modelsBySize[0],
        sonnet: modelsBySize[0],
        haiku: modelsBySize[0],
      };
    if (n === 2)
      return {
        opus: modelsBySize[0],
        sonnet: modelsBySize[1],
        haiku: modelsBySize[1],
      };
    return {
      opus: modelsBySize[0],
      sonnet: modelsBySize[Math.floor(n / 2)],
      haiku: modelsBySize[n - 1],
    };
  });

  let opusModel = $state("");
  let sonnetModel = $state("");
  let haikuModel = $state("");

  $effect(() => {
    opusModel = defaultTiers.opus;
    sonnetModel = defaultTiers.sonnet;
    haikuModel = defaultTiers.haiku;
  });

  let codexModel = $state("");
  let codexMcpPath = $state("/Users/username");
  let openClawModel = $state("");
  let piModel = $state("");
  $effect(() => {
    const def = modelsBySize.length > 0 ? modelsBySize[0] : "your-model-id";
    codexModel = def;
    openClawModel = def;
    piModel = def;
  });

  const claudeShellCommand = $derived(
    [
      `ANTHROPIC_BASE_URL=${apiUrl} \\`,
      `ANTHROPIC_API_KEY=x \\`,
      `ANTHROPIC_DEFAULT_OPUS_MODEL=${opusModel} \\`,
      `ANTHROPIC_DEFAULT_SONNET_MODEL=${sonnetModel} \\`,
      `ANTHROPIC_DEFAULT_HAIKU_MODEL=${haikuModel} \\`,
      `API_TIMEOUT_MS=3000000 \\`,
      `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1 \\`,
      `claude`,
    ].join("\n"),
  );

  const claudeSettingsJson = $derived(
    JSON.stringify(
      {
        env: {
          ANTHROPIC_BASE_URL: apiUrl,
          ANTHROPIC_API_KEY: "x",
          ANTHROPIC_DEFAULT_OPUS_MODEL: opusModel,
          ANTHROPIC_DEFAULT_SONNET_MODEL: sonnetModel,
          ANTHROPIC_DEFAULT_HAIKU_MODEL: haikuModel,
          API_TIMEOUT_MS: "3000000",
          CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC: "1",
        },
      },
      null,
      2,
    ),
  );

  const openCodeConfig = $derived.by(() => {
    const models: Record<string, Record<string, unknown>> = {};
    for (const modelId of runningModels) {
      const caps = modelCapabilities[modelId] || [];
      const ctxLen = modelContextLengths[modelId] || 0;
      const dialect = modelReasoningDialects[modelId];
      const entry: Record<string, unknown> = { name: modelId };
      if (ctxLen > 0) {
        entry.limit = { context: ctxLen, output: Math.min(ctxLen, 16384) };
      }
      if (caps.includes("vision")) {
        entry.modalities = { input: ["text", "image"], output: ["text"] };
      }
      // Reasoning round-trip: opencode's `interleaved` field tells the
      // openai-compatible adapter to send the assistant's prior
      // reasoning_content back in subsequent turns. Emit it for dialects
      // whose chat templates use prior reasoning:
      //   - `tool_conditional` (DeepSeek V3.2 / V4): wrapper preserves all
      //     reasoning when tools are present.
      //   - `post_last_user` (Qwen3-Thinking, GLM 4.5+, MiniMax M2.x):
      //     Jinja template reads reasoning_content for assistant turns since
      //     the last user message — exactly the tool-chain window.
      //   - `channel` (gpt-oss / Harmony): the model's Jinja template reads
      //     `message.thinking` rather than `message.reasoning_content`, but
      //     the server bridges `reasoning_content` → `thinking` before
      //     rendering, so the round-trip works through the standard field.
      // `suffix` (Kimi): reasoning lives in content; no separate field path.
      if (
        dialect === "tool_conditional" ||
        dialect === "post_last_user" ||
        dialect === "channel"
      ) {
        entry.interleaved = { field: "reasoning_content" };
      }
      models[modelId] = entry;
    }
    if (Object.keys(models).length === 0) {
      models["your-model-id"] = { name: "your-model-name" };
    }
    const firstModel =
      runningModels.length > 0 ? runningModels[0] : "your-model-id";
    return JSON.stringify(
      {
        $schema: "https://opencode.ai/config.json",
        provider: {
          nexus: {
            npm: "@ai-sdk/openai-compatible",
            name: "nexus",
            options: {
              baseURL: `${apiUrl}/v1`,
              apiKey: "x",
            },
            models,
          },
        },
        model: `nexus/${firstModel}`,
      },
      null,
      2,
    );
  });

  const codexShellCommand = $derived(`NEXUS_API_KEY=x npx @openai/codex`);

  const codexConfig = $derived(
    [
      `model = "${codexModel}"`,
      `model_provider = "nexus"`,
      ``,
      `[model_providers.nexus]`,
      `name = "nexus"`,
      `base_url = "${apiUrl}/v1"`,
      `env_key = "NEXUS_API_KEY"`,
      ``,
      `[mcp_servers.filesystem]`,
      `command = "npx"`,
      `args = ["-y", "@modelcontextprotocol/server-filesystem", "${codexMcpPath}"]`,
    ].join("\n"),
  );

  const openClawConfig = $derived(
    JSON.stringify(
      {
        gateway: { mode: "local" },
        models: {
          providers: {
            nexus: {
              baseUrl: `${apiUrl}/v1`,
              apiKey: "x",
              api: "openai-completions",
              models: [
                {
                  id: openClawModel,
                  name: "nexus local",
                  input: (modelCapabilities[openClawModel] || []).includes(
                    "vision",
                  )
                    ? ["text", "image"]
                    : ["text"],
                },
              ],
            },
          },
        },
        agents: {
          defaults: {
            model: `nexus/${openClawModel}`,
          },
        },
      },
      null,
      2,
    ),
  );

  const piModelsJson = $derived.by(() => {
    const models: Record<string, unknown>[] = [];
    for (const modelId of runningModels) {
      const caps = modelCapabilities[modelId] || [];
      const ctxLen = modelContextLengths[modelId] || 0;
      const entry: Record<string, unknown> = { id: modelId };
      if (caps.includes("vision")) {
        entry.input = ["text", "image"];
      }
      // Mark thinking-capable models so pi surfaces its thinking-level selector
      // for them. nexus capability strings: "thinking" (model emits reasoning
      // content) and "thinking_toggle" (user can turn it on/off).
      if (caps.includes("thinking") || caps.includes("thinking_toggle")) {
        entry.reasoning = true;
      }
      if (ctxLen > 0) {
        entry.contextWindow = ctxLen;
      }
      models.push(entry);
    }
    if (models.length === 0) {
      models.push({ id: "your-model-id" });
    }
    return JSON.stringify(
      {
        providers: {
          nexus: {
            baseUrl: `${apiUrl}/v1`,
            api: "openai-completions",
            apiKey: "nexus",
            compat: {
              supportsDeveloperRole: false,
              // nexus's OpenAI surface takes a boolean `enable_thinking` toggle,
              // not graded effort levels, so disable pi's `reasoning_effort`
              // parameter and use the matching top-level-boolean format.
              supportsReasoningEffort: false,
              thinkingFormat: "qwen",
            },
            models,
          },
        },
      },
      null,
      2,
    );
  });

  const piShellCommand = $derived(`pi --provider nexus --model ${piModel}`);

  const ollamaCommand = $derived(
    `OLLAMA_HOST=${apiUrl}/ollama ollama run ${modelsBySize.length > 0 ? modelsBySize[0] : "your-model-id"}`,
  );

  const openWebUiCommand = $derived(
    [
      `docker run -d -p 3000:8080 \\`,
      `  -e OLLAMA_BASE_URL=${apiUrl.replace("localhost", "host.docker.internal")}/ollama \\`,
      `  -v open-webui:/app/backend/data \\`,
      `  --name open-webui \\`,
      `  ghcr.io/open-webui/open-webui:main`,
    ].join("\n"),
  );

  const n8nDockerCommand = $derived(
    [
      `docker run -d -p 5678:5678 \\`,
      `  -v n8n_data:/home/node/.n8n \\`,
      `  --name n8n \\`,
      `  docker.n8n.io/n8nio/n8n`,
    ].join("\n"),
  );

  const n8nCredentialSteps = $derived(
    [
      `1. Go to Credentials → Add Credential → search "OpenAI API"`,
      `2. Set API Key to: x`,
      `3. Set Base URL to: ${apiUrl.replace("127.0.0.1", "host.docker.internal").replace("localhost", "host.docker.internal")}/v1`,
      `4. Save the credential`,
    ].join("\n"),
  );

  const n8nWorkflowSteps = $derived(
    [
      `1. Create a new workflow → "Start from Scratch"`,
      `2. Add an "AI Agent" or "Basic LLM Chain" node`,
      `3. Inside it, add an "OpenAI Chat Model" sub-node`,
      `4. Select the OpenAI credential you just created`,
      `5. Set Model to "From list" and pick your model (e.g. ${modelsBySize.length > 0 ? modelsBySize[0] : "your-model-id"})`,
      `6. Optionally toggle "Use Responses API", add Built-in Tools, or click "Add Option" for sampling settings`,
      `7. Connect a "Chat Trigger" node for interactive chat`,
      `8. On the Chat Trigger, enable "Allow File Uploads" for vision`,
    ].join("\n"),
  );

  const firefoxConfig = $derived(
    [
      `1. Open about:config in Firefox`,
      `2. Set browser.ml.chat.enabled to true`,
      `3. Set browser.ml.chat.hideLocalhost to false`,
      `4. Set browser.ml.chat.provider to: ${apiUrl}/`,
    ].join("\n"),
  );

  const tabs = [
    "Claude Code",
    "OpenCode",
    "Codex",
    "OpenClaw",
    "Pi",
    "Open WebUI",
    "n8n",
    "Firefox",
  ] as const;
  type Tab = (typeof tabs)[number];
  const stored = browser ? localStorage.getItem("nexus-integrations-tab") : null;
  let activeTab = $state<Tab>(
    stored && tabs.includes(stored as Tab) ? (stored as Tab) : "Claude Code",
  );
  $effect(() => {
    if (browser) localStorage.setItem("nexus-integrations-tab", activeTab);
  });

  const selectClass =
    "bg-black/30 border border-nexus-light-gray/20 rounded px-2 py-1.5 text-white font-mono text-xs focus:border-nexus-yellow/50 focus:outline-none appearance-none cursor-pointer";

  onMount(async () => {
    refreshState();
    refreshLlamaStatus();
    try {
      const net = await fetch("/network/addresses");
      if (net.ok) {
        const data = (await net.json()) as { origins?: string[] };
        networkOrigins = data.origins || [];
      }
    } catch {
      /* ignore */
    }
    try {
      const resp = await fetch("/v1/models");
      const data = (await resp.json()) as {
        data: {
          id: string;
          capabilities: string[];
          context_length: number;
          reasoning_dialect?: string;
        }[];
      };
      const caps: Record<string, string[]> = {};
      const ctxs: Record<string, number> = {};
      const dialects: Record<string, string> = {};
      for (const model of data.data) {
        caps[model.id] = model.capabilities || [];
        if (model.context_length > 0) ctxs[model.id] = model.context_length;
        if (model.reasoning_dialect)
          dialects[model.id] = model.reasoning_dialect;
      }
      modelCapabilities = caps;
      modelContextLengths = ctxs;
      modelReasoningDialects = dialects;
    } catch {
      /* ignore */
    }
  });
</script>

<div class="min-h-screen bg-nexus-dark-gray flex flex-col">
  <HeaderNav showHome={true} />

  <main
    class="flex-1 max-w-3xl mx-auto w-full px-4 md:px-6 py-8"
    in:fade={{ duration: 200 }}
  >
    <div class="mb-8">
      <h1
        class="text-white text-xl md:text-2xl font-semibold tracking-wide mb-2"
      >
        Integrations
      </h1>
      <p class="text-nexus-light-gray/60 text-sm">
        Connect external tools to your nexus cluster.
      </p>
    </div>

    <!-- Status -->
    <div class="mb-8 space-y-4">
      <div>
        <span class="text-nexus-light-gray/70 text-xs uppercase tracking-wider"
          >API Endpoint</span
        >
        <span class="text-white font-mono text-sm ml-2">{apiUrl}</span>
      </div>
      {#if runningModels.length > 0}
        <div class="text-nexus-light-gray/50 text-xs mt-2">
          Running model{runningModels.length > 1 ? "s" : ""}:
          <ul class="mt-1 space-y-0.5 list-none">
            {#each runningModels as model}
              <li class="text-nexus-yellow font-mono">{model}</li>
            {/each}
          </ul>
        </div>
      {:else}
        <p class="text-nexus-light-gray/40 text-xs mt-2 italic">
          No models currently running
        </p>
      {/if}
      {#if backendStatuses.length > 0}
        <div class="grid gap-2">
          {#each backendStatuses as status}
            <div class="border border-nexus-light-gray/10 bg-black/20 rounded px-3 py-2 text-xs font-mono">
              <div class="flex flex-wrap items-center gap-2 text-white/75">
                <span class="text-nexus-yellow">{status.modelId}</span>
                <span>{status.backend}</span>
                <span>{status.mode}</span>
                <span class={status.ready ? "text-green-400" : "text-white/35"}>
                  {status.ready ? "ready" : "loading"}
                </span>
              </div>
              <div class="text-white/40 mt-1">
                coordinator {status.coordinator} · rpc workers {status.rpcWorkers}
                {#if status.llamaServerPort}
                  · llama-server :{status.llamaServerPort}
                {/if}
              </div>
            </div>
          {/each}
        </div>
      {/if}
    </div>

    <!-- llama.cpp Controls -->
    <div class="mb-8 border border-nexus-light-gray/10 bg-black/20 rounded px-4 py-4">
      <div class="flex flex-col md:flex-row md:items-start md:justify-between gap-3 mb-3">
        <div>
          <h2 class="text-white text-sm font-semibold tracking-wide mb-1">
            llama.cpp
          </h2>
          <p class="text-nexus-light-gray/50 text-xs">
            Manage llama.cpp support for GGUF models. Single-node runs use
            llama-server; rpc-server is only needed for multi-node RPC workers.
          </p>
        </div>
        <button
          type="button"
          onclick={refreshLlamaStatus}
          class="self-start px-2 py-1 rounded border border-white/10 text-white/50 hover:text-nexus-yellow hover:border-nexus-yellow/30 text-xs font-mono"
        >
          Refresh
        </button>
      </div>

      {#if llamaStatus}
        <div class="grid gap-2 text-xs font-mono text-nexus-light-gray/70 mb-3">
          <div class="flex items-center gap-3">
            <span class="text-nexus-light-gray/40 uppercase w-32">llama-server</span>
            <span
              class={llamaStatus.llama_server_path
                ? "text-green-400"
                : "text-red-300"}
            >
              {llamaStatus.llama_server_path || "missing"}
            </span>
          </div>
          <div class="flex items-center gap-3">
            <span class="text-nexus-light-gray/40 uppercase w-32">rpc-server</span>
            <span
              class={llamaStatus.rpc_server_path ? "text-green-400" : "text-yellow-300"}
            >
              {llamaStatus.rpc_server_path || "missing for multi-node"}
            </span>
          </div>
          <div class="flex items-center gap-3">
            <span class="text-nexus-light-gray/40 uppercase w-32">RPC status</span>
            <span class={llamaStatus.rpc_running ? "text-green-400" : "text-white/45"}>
              {llamaStatus.rpc_running
                ? `running${llamaStatus.rpc_endpoint ? ` at ${llamaStatus.rpc_endpoint}` : ""}`
                : "stopped"}
            </span>
          </div>
          {#if llamaStatus.error}
            <div class="text-red-300 break-words">{llamaStatus.error}</div>
          {/if}
          {#if llamaStatus.llama_server_path && !llamaStatus.rpc_server_path}
            <div class="text-yellow-200/80 break-words">
              Ubuntu's llama.cpp package provides llama-server but not rpc-server.
              Single-node GGUF launch can still work; multi-node llama.cpp RPC
              requires building rpc-server from llama.cpp source on worker nodes.
            </div>
          {/if}
        </div>

        <div class="flex flex-wrap gap-2">
          {#if !llamaStatus.llama_server_path && !llamaStatus.llama_cli_path}
            <button
              type="button"
              onclick={() => runLlamaAction("/llama-cpp/install", "Install llama.cpp")}
              disabled={llamaBusy || !llamaStatus.apt_available}
              class="px-3 py-1.5 text-xs font-mono uppercase tracking-wider bg-nexus-yellow/10 text-nexus-yellow border border-nexus-yellow/30 rounded hover:bg-nexus-yellow/20 disabled:opacity-50"
            >
              {llamaBusy ? "Working..." : "Install llama.cpp"}
            </button>
          {/if}
          {#if !llamaStatus.rpc_server_path}
            <button
              type="button"
              onclick={() =>
                runLlamaAction("/llama-cpp/install-rpc", "Install RPC server")}
              disabled={llamaBusy}
              class="px-3 py-1.5 text-xs font-mono uppercase tracking-wider bg-yellow-500/10 text-yellow-200 border border-yellow-300/30 rounded hover:bg-yellow-500/20 disabled:opacity-50"
            >
              {llamaBusy ? "Working..." : "Install RPC server"}
            </button>
          {/if}
          {#if llamaStatus.rpc_server_path && llamaStatus.rpc_running}
            <button
              type="button"
              onclick={() => runLlamaAction("/llama-cpp/stop-rpc", "Stop RPC")}
              disabled={llamaBusy}
              class="px-3 py-1.5 text-xs font-mono uppercase tracking-wider border border-white/10 text-white/60 rounded hover:text-red-300 hover:border-red-300/30 disabled:opacity-50"
            >
              Stop RPC
            </button>
          {:else if llamaStatus.rpc_server_path}
            <button
              type="button"
              onclick={() => runLlamaAction("/llama-cpp/start-rpc", "Start RPC")}
              disabled={llamaBusy || !llamaStatus.rpc_server_path}
              class="px-3 py-1.5 text-xs font-mono uppercase tracking-wider bg-green-500/10 text-green-300 border border-green-400/30 rounded hover:bg-green-500/20 disabled:opacity-50"
            >
              Start RPC
            </button>
          {:else}
            <button
              type="button"
              disabled
              class="px-3 py-1.5 text-xs font-mono uppercase tracking-wider bg-white/5 text-white/30 border border-white/10 rounded opacity-70"
            >
              RPC unavailable
            </button>
          {/if}
          <button
            type="button"
            onclick={() => {
              if (llamaStatus) copyValue(llamaStatus.install_command, "install command");
            }}
            class="px-3 py-1.5 text-xs font-mono uppercase tracking-wider border border-white/10 text-white/50 rounded hover:text-nexus-yellow hover:border-nexus-yellow/30"
          >
            Copy Install Command
          </button>
          <button
            type="button"
            onclick={() => {
              if (llamaStatus)
                copyValue(llamaStatus.rpc_install_command, "RPC install command");
            }}
            class="px-3 py-1.5 text-xs font-mono uppercase tracking-wider border border-white/10 text-white/50 rounded hover:text-nexus-yellow hover:border-nexus-yellow/30"
          >
            Copy RPC Build Command
          </button>
        </div>

        {#if !llamaStatus.apt_available}
          <div class="text-xs text-yellow-200/80 font-mono mt-3">
            apt-get was not found. Install llama.cpp manually for this host.
          </div>
        {/if}
      {:else}
        <div class="text-white/40 text-xs font-mono">Loading llama.cpp status...</div>
      {/if}

      {#if llamaAction && !llamaAction.ok}
        <div class="mt-3 border border-red-400/20 bg-red-500/5 rounded p-3 text-xs font-mono">
          <div class="text-red-300 mb-2">{llamaAction.message}</div>
          <div class="text-white/45 mb-1">Manual command:</div>
          <pre class="text-white/75 whitespace-pre-wrap break-words">{llamaAction.manual_command}</pre>
          {#if llamaAction.stderr}
            <div class="text-white/45 mt-2 mb-1">stderr:</div>
            <pre class="text-red-200/80 whitespace-pre-wrap break-words">{llamaAction.stderr}</pre>
          {/if}
          {#if llamaAction.stdout}
            <div class="text-white/45 mt-2 mb-1">stdout:</div>
            <pre class="text-white/65 whitespace-pre-wrap break-words">{llamaAction.stdout}</pre>
          {/if}
        </div>
      {/if}
    </div>

    <!-- API Endpoints -->
    <div class="mb-8">
      <div class="grid gap-2 text-xs font-mono text-nexus-light-gray/70">
        {#each [
          ["OpenAI Base URL", openAiBaseUrl],
          ["Chat Completions", chatCompletionsUrl],
          ["Models", modelsUrl],
          ["Model", selectedExternalModel],
        ] as item}
          <div
            class="flex items-center gap-3 bg-black/20 border border-nexus-light-gray/10 rounded px-3 py-2"
          >
            <span class="text-nexus-light-gray/40 text-[10px] uppercase w-32"
              >{item[0]}</span
            >
            <span class="text-white/80 flex-1 truncate">{item[1]}</span>
            <button
              type="button"
              onclick={() => copyValue(item[1], item[0])}
              class="px-2 py-1 rounded border border-white/10 text-white/50 hover:text-nexus-yellow hover:border-nexus-yellow/30"
            >
              Copy
            </button>
          </div>
        {/each}
        <div
          class="bg-black/20 border border-nexus-light-gray/10 rounded px-3 py-2"
        >
          <div class="flex items-center justify-between gap-3 mb-2">
            <span class="text-nexus-light-gray/40 text-[10px] uppercase"
              >Example curl</span
            >
            <button
              type="button"
              onclick={() => copyValue(exampleCurl, "curl command")}
              class="px-2 py-1 rounded border border-white/10 text-white/50 hover:text-nexus-yellow hover:border-nexus-yellow/30"
            >
              Copy
            </button>
          </div>
          <pre class="text-white/75 whitespace-pre-wrap break-words">{exampleCurl}</pre>
        </div>
      </div>
    </div>

    <!-- Tabs -->
    <div
      class="flex flex-wrap gap-2 mb-6 border-b border-nexus-light-gray/10 pb-3"
    >
      {#each tabs as tab}
        <button
          onclick={() => (activeTab = tab)}
          class="px-3 py-1.5 text-xs rounded-md transition-all cursor-pointer
            {activeTab === tab
            ? 'bg-nexus-yellow/15 text-nexus-yellow border border-nexus-yellow/30'
            : 'text-nexus-light-gray/60 hover:text-white/80 border border-transparent hover:border-nexus-light-gray/20'}"
        >
          {tab}
        </button>
      {/each}
    </div>

    <!-- Tab Content -->
    <div class="space-y-4">
      {#if activeTab === "Claude Code"}
        {#if runningModels.length > 1}
          <div class="grid grid-cols-3 gap-3 text-xs">
            {#each [{ label: "Opus", bind: () => opusModel, set: (v: string) => (opusModel = v) }, { label: "Sonnet", bind: () => sonnetModel, set: (v: string) => (sonnetModel = v) }, { label: "Haiku", bind: () => haikuModel, set: (v: string) => (haikuModel = v) }] as tier}
              <div>
                <span
                  class="text-nexus-light-gray/50 text-[10px] uppercase tracking-wider block mb-1"
                  >{tier.label}</span
                >
                <select
                  value={tier.bind()}
                  onchange={(e) =>
                    tier.set((e.target as HTMLSelectElement).value)}
                  class="w-full {selectClass}"
                >
                  {#each runningModels as model}
                    <option value={model}>{model.split("/").pop()}</option>
                  {/each}
                </select>
              </div>
            {/each}
          </div>
        {/if}
        <IntegrationCard
          title="Shell Command"
          subtitle="Run in terminal"
          description="Launch Claude Code with nexus as the backend. Paste this into your terminal."
          config={claudeShellCommand}
          language="bash"
        />
        <IntegrationCard
          title="Settings File"
          subtitle="~/.claude/settings.json"
          description="Or add this to your Claude Code settings for persistent configuration."
          config={claudeSettingsJson}
        />
      {:else if activeTab === "OpenCode"}
        <IntegrationCard
          title="Config File"
          subtitle="opencode.json"
          description="Add this to your project root or ~/.config/opencode/opencode.json for global config. Vision models automatically get image input modality."
          config={openCodeConfig}
        />
      {:else if activeTab === "Codex"}
        <div class="flex gap-3 text-xs">
          {#if runningModels.length > 1}
            <div>
              <span
                class="text-nexus-light-gray/50 text-[10px] uppercase tracking-wider block mb-1"
                >Model</span
              >
              <select bind:value={codexModel} class={selectClass}>
                {#each runningModels as model}
                  <option value={model}>{model.split("/").pop()}</option>
                {/each}
              </select>
            </div>
          {/if}
          <div class="flex-1">
            <span
              class="text-nexus-light-gray/50 text-[10px] uppercase tracking-wider block mb-1"
              >MCP Filesystem Path</span
            >
            <input
              type="text"
              bind:value={codexMcpPath}
              class="w-full bg-black/30 border border-nexus-light-gray/20 rounded px-2 py-1.5 text-white font-mono text-xs focus:border-nexus-yellow/50 focus:outline-none"
            />
          </div>
        </div>
        <IntegrationCard
          title="Config File"
          subtitle="~/.codex/config.toml"
          description="Add this to your Codex CLI config so the model and provider persist."
          config={codexConfig}
        />
        <IntegrationCard
          title="Shell Command"
          subtitle="Run in terminal"
          description="Launch Codex with nexus as the backend."
          config={codexShellCommand}
          language="bash"
        />
      {:else if activeTab === "OpenClaw"}
        {#if runningModels.length > 1}
          <div class="text-xs">
            <span
              class="text-nexus-light-gray/50 text-[10px] uppercase tracking-wider block mb-1"
              >Model</span
            >
            <select bind:value={openClawModel} class={selectClass}>
              {#each runningModels as model}
                <option value={model}>{model.split("/").pop()}</option>
              {/each}
            </select>
          </div>
        {/if}
        <IntegrationCard
          title="Config File"
          subtitle="~/.openclaw/openclaw.json"
          description="Add this to your OpenClaw config. If you haven't installed OpenClaw yet, run: npm install -g openclaw@latest"
          config={openClawConfig}
        />
        <IntegrationCard
          title="Setup Commands"
          subtitle="Run in terminal"
          description="After saving the config, run these commands to fix metadata and start the gateway."
          config={`openclaw doctor --fix${(modelCapabilities[openClawModel] || []).includes("vision") ? `\nopenclaw models set-image nexus/${openClawModel}` : ""}\nopenclaw gateway &\nopenclaw dashboard`}
          language="bash"
        />
      {:else if activeTab === "Pi"}
        {#if runningModels.length > 1}
          <div class="text-xs">
            <span
              class="text-nexus-light-gray/50 text-[10px] uppercase tracking-wider block mb-1"
              >Model</span
            >
            <select bind:value={piModel} class={selectClass}>
              {#each runningModels as model}
                <option value={model}>{model.split("/").pop()}</option>
              {/each}
            </select>
          </div>
        {/if}
        <IntegrationCard
          title="Models Config"
          subtitle="~/.pi/agent/models.json"
          description="Register nexus as a custom provider in pi. Create or edit this file, then run pi and pick an nexus model via /model. Install pi with: npm install -g @mariozechner/pi-coding-agent"
          config={piModelsJson}
        />
        <IntegrationCard
          title="Shell Command"
          subtitle="Run in terminal"
          description="Launch pi directly with the nexus provider and model selected."
          config={piShellCommand}
          language="bash"
        />
      {:else if activeTab === "Open WebUI"}
        <IntegrationCard
          title="1. Start Open WebUI"
          subtitle="Run in terminal"
          description="Run this to start Open WebUI."
          config={openWebUiCommand}
          language="bash"
        />
        <IntegrationCard
          title="2. Open & Select Model"
          subtitle="http://localhost:3000"
          description={`Open http://localhost:3000 in your browser. Select the running model from the dropdown at the top: ${runningModels.length > 0 ? runningModels.join(", ") : "no models running"}`}
          config={"open http://localhost:3000"}
          language="bash"
        />
        <IntegrationCard
          title="Ollama CLI"
          subtitle="Run in terminal"
          description="Or use the Ollama CLI directly."
          config={ollamaCommand}
          language="bash"
        />
      {:else if activeTab === "n8n"}
        <IntegrationCard
          title="1. Start n8n"
          subtitle="Run in terminal"
          description="Start n8n with Docker. If you already have n8n running, skip this step."
          config={n8nDockerCommand}
          language="bash"
        />
        <IntegrationCard
          title="2. Open n8n"
          subtitle="http://localhost:5678"
          description="Open n8n in your browser. If this is your first time, complete the setup and select 'Start from Scratch' when prompted."
          config={"open http://localhost:5678"}
          language="bash"
        />
        <IntegrationCard
          title="3. Add OpenAI Credential"
          subtitle="n8n UI → Credentials"
          description="Create an OpenAI credential pointing at your nexus cluster."
          config={n8nCredentialSteps}
        />
        <IntegrationCard
          title="4. Build a Workflow"
          subtitle="n8n UI → Workflows"
          description="Create a workflow that uses your nexus-powered model."
          config={n8nWorkflowSteps}
        />
      {:else if activeTab === "Firefox"}
        <IntegrationCard
          title="Firefox AI Chatbot"
          subtitle="about:config"
          description="Use the nexus dashboard as Firefox's built-in AI chatbot. Requires Firefox 130+."
          config={firefoxConfig}
        />
      {/if}
    </div>
  </main>
</div>
