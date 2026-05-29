<script lang="ts">
  import { fade } from "svelte/transition";
  import HeaderNav from "$lib/components/HeaderNav.svelte";
  import { addToast } from "$lib/stores/toast.svelte";
  import { onDestroy, onMount } from "svelte";

  type LocalModel = {
    id: string;
    name?: string;
    storage_size_megabytes?: number;
    family?: string;
    quantization?: string;
    base_model?: string;
    path?: string | null;
    backend?: string;
    backend_available?: boolean;
    status?: string;
    status_detail?: string;
  };

  type GgufFile = {
    filename: string;
    size_bytes?: number | null;
  };

  type DownloadJob = {
    job_id: string;
    status: "pending" | "running" | "completed" | "failed";
    repo_id: string;
    filename?: string | null;
    downloaded_bytes: number;
    total_bytes?: number | null;
    path: string;
    error?: string | null;
    model_id?: string | null;
    model?: LocalModel | null;
  };

  type LegacyGgufFile = {
    path: string;
    size_bytes: number;
    suggested_model_id: string;
  };

  type GgufRuntime = {
    model: LocalModel;
    instance_id?: string | null;
    running: boolean;
    runnable: boolean;
    readiness: string;
    readiness_detail: string;
    llama_server_path?: string | null;
    rpc_server_path?: string | null;
    command: string[];
    preset: string;
    preset_args: string[];
    custom_args: string;
    last_launch_error: string;
    last_tokens_per_second?: number | null;
  };

  type RunModelResponse = {
    ok: boolean;
    message: string;
    runtime: GgufRuntime;
  };

  const runtimePresets = [
    { id: "safe_cpu", label: "Safe CPU" },
    { id: "fast_cpu", label: "Fast CPU" },
    { id: "large_context", label: "Large Context" },
    { id: "low_memory", label: "Low Memory" },
    { id: "custom", label: "Custom" },
  ];

  let models = $state<LocalModel[]>([]);
  let isLoadingModels = $state(false);
  let repoInput = $state("");
  let ggufFiles = $state<GgufFile[]>([]);
  let selectedFile = $state("");
  let localPathInput = $state("");
  let isListingFiles = $state(false);
  let isRegisteringLocal = $state(false);
  let downloadJobs = $state<DownloadJob[]>([]);
  let legacyRoot = $state("");
  let legacyFiles = $state<LegacyGgufFile[]>([]);
  let runningModelIds = $state<Set<string>>(new Set());
  let runtimeByModel = $state<Record<string, GgufRuntime>>({});
  let busyModelIds = $state<Set<string>>(new Set());
  let selectedPreset = $state("safe_cpu");
  let customArgs = $state("");
  let pollTimer: ReturnType<typeof setInterval> | null = null;

  function formatBytes(bytes: number | null | undefined): string {
    if (!bytes || bytes <= 0) return "0 B";
    const units = ["B", "KB", "MB", "GB", "TB"];
    let value = bytes;
    let unitIndex = 0;
    while (value >= 1024 && unitIndex < units.length - 1) {
      value /= 1024;
      unitIndex += 1;
    }
    return `${value.toFixed(unitIndex === 0 ? 0 : 1)} ${units[unitIndex]}`;
  }

  function modelSize(model: LocalModel): string {
    return formatBytes((model.storage_size_megabytes || 0) * 1024 * 1024);
  }

  function jobPercentage(job: DownloadJob): number {
    if (!job.total_bytes || job.total_bytes <= 0) return 0;
    return Math.min(100, (job.downloaded_bytes / job.total_bytes) * 100);
  }

  function extractRunningModelIds(instances: unknown): Set<string> {
    const ids = new Set<string>();
    if (!instances || typeof instances !== "object") return ids;
    for (const value of Object.values(instances as Record<string, unknown>)) {
      if (!value || typeof value !== "object") continue;
      const entries = Object.entries(value as Record<string, unknown>);
      if (entries.length !== 1) continue;
      const data = entries[0][1];
      if (!data || typeof data !== "object") continue;
      const assignments = (data as { shardAssignments?: { modelId?: string } })
        .shardAssignments;
      if (assignments?.modelId) ids.add(assignments.modelId);
    }
    return ids;
  }

  function modelStatus(model: LocalModel): {
    label: string;
    className: string;
    detail: string;
  } {
    if (runningModelIds.has(model.id)) {
      return {
        label: "Running",
        className: "bg-teal-500/10 text-teal-300",
        detail: "Model has an active Nexus instance",
      };
    }
    if (model.status === "missing_file") {
      return {
        label: "Missing file",
        className: "bg-red-500/10 text-red-300",
        detail: model.status_detail || "The registered GGUF path no longer exists",
      };
    }
    if (model.status === "missing_runtime") {
      return {
        label: "Missing llama.cpp",
        className: "bg-yellow-500/10 text-yellow-300",
        detail:
          model.status_detail || "Install llama.cpp and put llama-server on PATH",
      };
    }
    if (model.status === "runnable") {
      return {
        label: "Runnable",
        className: "bg-green-500/10 text-green-300",
        detail: model.status_detail || "Ready to launch with llama.cpp",
      };
    }
    return {
      label: "Registered",
      className: "bg-white/10 text-white/60",
      detail: model.status_detail || "Registered in Nexus",
    };
  }

  async function copy(value: string, label: string) {
    await navigator.clipboard.writeText(value);
    addToast({ type: "success", message: `Copied ${label}` });
  }

  async function fetchModels() {
    isLoadingModels = true;
    try {
      const [response, instancesResponse] = await Promise.all([
        fetch("/models"),
        fetch("/state/instances").catch(() => null),
      ]);
      if (!response.ok) throw new Error(`Failed to load models: ${response.status}`);
      const data = await response.json();
      models = (data.data || []).filter(
        (model: LocalModel) => model.family === "gguf" && model.path,
      );
      if (instancesResponse?.ok) {
        runningModelIds = extractRunningModelIds(await instancesResponse.json());
      }
      await Promise.all(models.map((model) => fetchRuntime(model.id)));
    } catch (error) {
      addToast({
        type: "error",
        message: error instanceof Error ? error.message : "Failed to load models",
      });
    } finally {
      isLoadingModels = false;
    }
  }

  async function fetchLegacyGgufs() {
    try {
      const response = await fetch("/models/legacy-gguf-files");
      if (!response.ok) return;
      const data = await response.json();
      legacyRoot = data.root || "";
      legacyFiles = data.files || [];
    } catch {
      legacyFiles = [];
    }
  }

  async function refreshAll() {
    await Promise.all([fetchModels(), fetchLegacyGgufs()]);
  }

  function setModelBusy(modelId: string, busy: boolean) {
    const next = new Set(busyModelIds);
    if (busy) next.add(modelId);
    else next.delete(modelId);
    busyModelIds = next;
  }

  async function fetchRuntime(modelId: string) {
    const params = new URLSearchParams({
      preset: selectedPreset,
      custom_args: customArgs,
    });
    const response = await fetch(
      `/models/${encodeURIComponent(modelId)}/runtime?${params}`,
    );
    if (!response.ok) return;
    const runtime = (await response.json()) as GgufRuntime;
    runtimeByModel = { ...runtimeByModel, [modelId]: runtime };
  }

  async function runModel(modelId: string) {
    setModelBusy(modelId, true);
    try {
      const response = await fetch(`/models/${encodeURIComponent(modelId)}/run`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ preset: selectedPreset, custom_args: customArgs }),
      });
      const data = (await response.json()) as RunModelResponse;
      runtimeByModel = { ...runtimeByModel, [modelId]: data.runtime };
      addToast({ type: data.ok ? "success" : "error", message: data.message });
      await fetchModels();
    } catch (error) {
      addToast({
        type: "error",
        message: error instanceof Error ? error.message : "Failed to start model",
      });
    } finally {
      setModelBusy(modelId, false);
    }
  }

  async function stopModel(modelId: string) {
    setModelBusy(modelId, true);
    try {
      const response = await fetch(`/models/${encodeURIComponent(modelId)}/run`, {
        method: "DELETE",
      });
      const data = (await response.json()) as RunModelResponse;
      runtimeByModel = { ...runtimeByModel, [modelId]: data.runtime };
      addToast({ type: data.ok ? "success" : "error", message: data.message });
      await fetchModels();
    } catch (error) {
      addToast({
        type: "error",
        message: error instanceof Error ? error.message : "Failed to stop model",
      });
    } finally {
      setModelBusy(modelId, false);
    }
  }

  async function installLlamaCpp() {
    try {
      const response = await fetch("/llama-cpp/install", { method: "POST" });
      const data = await response.json();
      addToast({ type: data.ok ? "success" : "error", message: data.message });
      await fetchModels();
    } catch (error) {
      addToast({
        type: "error",
        message:
          error instanceof Error ? error.message : "Failed to install llama.cpp",
      });
    }
  }

  function testModel(modelId: string) {
    window.location.href = `/#/model-studio?model=${encodeURIComponent(modelId)}`;
  }

  function curlForModel(modelId: string): string {
    return [
      "curl http://127.0.0.1:52415/v1/chat/completions \\",
      '  -H "Content-Type: application/json" \\',
      `  -d '{"model":"${modelId}","messages":[{"role":"user","content":"Say OK"}],"max_tokens":32}'`,
    ].join("\n");
  }

  async function listGgufFiles() {
    const repo = repoInput.trim();
    if (!repo) return;
    isListingFiles = true;
    ggufFiles = [];
    selectedFile = "";
    try {
      const response = await fetch(
        `/models/gguf-files?repo_id=${encodeURIComponent(repo)}`,
      );
      if (!response.ok) {
        const err = await response.json().catch(() => null);
        throw new Error(err?.detail || `Failed to find GGUF files: ${response.status}`);
      }
      const data = await response.json();
      ggufFiles = data.files || [];
      selectedFile = ggufFiles[0]?.filename || "";
    } catch (error) {
      addToast({
        type: "error",
        message:
          error instanceof Error ? error.message : "Failed to find GGUF files",
      });
    } finally {
      isListingFiles = false;
    }
  }

  async function startDownload() {
    const repo = repoInput.trim();
    if (!repo || !selectedFile) return;
    try {
      const response = await fetch("/models/download-gguf", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ repo_id: repo, filename: selectedFile }),
      });
      if (!response.ok) {
        const err = await response.json().catch(() => null);
        throw new Error(err?.detail || `Failed to start download: ${response.status}`);
      }
      const job = await response.json();
      downloadJobs = [
        {
          job_id: job.job_id,
          status: job.status,
          repo_id: job.repo_id,
          filename: job.filename,
          downloaded_bytes: 0,
          total_bytes: ggufFiles.find((f) => f.filename === selectedFile)?.size_bytes,
          path: "",
        },
        ...downloadJobs,
      ];
      addToast({ type: "success", message: "GGUF download started" });
      ensurePolling();
    } catch (error) {
      addToast({
        type: "error",
        message:
          error instanceof Error ? error.message : "Failed to start download",
      });
    }
  }

  async function registerLocalGguf(path = localPathInput.trim()) {
    if (!path) return;
    isRegisteringLocal = true;
    try {
      const response = await fetch("/models/register-gguf", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ path }),
      });
      if (!response.ok) {
        const err = await response.json().catch(() => null);
        throw new Error(err?.detail || `Failed to register GGUF: ${response.status}`);
      }
      const model: LocalModel = await response.json();
      addToast({ type: "success", message: `Registered ${model.name || model.id}` });
      localPathInput = "";
      legacyFiles = legacyFiles.filter((file) => file.path !== path);
      await fetchModels();
    } catch (error) {
      addToast({
        type: "error",
        message:
          error instanceof Error ? error.message : "Failed to register GGUF",
      });
    } finally {
      isRegisteringLocal = false;
    }
  }

  async function pollJobs() {
    const active = downloadJobs.filter(
      (job) => job.status === "pending" || job.status === "running",
    );
    if (active.length === 0) {
      stopPolling();
      return;
    }
    const updated = [...downloadJobs];
    for (const job of active) {
      try {
        const response = await fetch(`/models/gguf-downloads/${job.job_id}`);
        if (!response.ok) continue;
        const next: DownloadJob = await response.json();
        const index = updated.findIndex((j) => j.job_id === job.job_id);
        if (index >= 0) updated[index] = next;
        if (next.status === "completed") {
          await fetchModels();
        }
      } catch {
        // Keep polling.
      }
    }
    downloadJobs = updated;
  }

  function ensurePolling() {
    if (pollTimer) return;
    pollTimer = setInterval(pollJobs, 1000);
  }

  function stopPolling() {
    if (!pollTimer) return;
    clearInterval(pollTimer);
    pollTimer = null;
  }

  onMount(() => {
    refreshAll();
  });

  onDestroy(stopPolling);
</script>

<div class="min-h-screen bg-nexus-dark-gray flex flex-col">
  <HeaderNav showHome={true} />

  <main
    class="flex-1 max-w-5xl mx-auto w-full px-4 md:px-6 py-8"
    in:fade={{ duration: 200 }}
  >
    <div class="flex flex-col md:flex-row md:items-end md:justify-between gap-4 mb-8">
      <div>
        <h1 class="text-white text-xl md:text-2xl font-semibold tracking-wide mb-2">
          Local Models
        </h1>
        <p class="text-nexus-light-gray/60 text-sm">
          Download and manage GGUF models stored on this machine.
        </p>
      </div>
      <button
        type="button"
        onclick={refreshAll}
        class="self-start md:self-auto px-3 py-2 text-xs font-mono uppercase tracking-wider border border-nexus-yellow/30 text-nexus-yellow rounded hover:bg-nexus-yellow/10"
      >
        Refresh
      </button>
    </div>

    <section class="border border-nexus-yellow/10 bg-black/20 rounded-lg p-4 mb-8">
      <h2 class="text-sm font-mono uppercase tracking-wider text-white/70 mb-3">
        Import GGUF
      </h2>
      <div class="mb-5 border-b border-white/10 pb-5">
        <div class="text-xs font-mono uppercase tracking-wider text-white/45 mb-2">
          Register Local File
        </div>
        <div class="flex flex-col md:flex-row gap-2">
          <input
            type="text"
            bind:value={localPathInput}
            onkeydown={(e) => {
              if (e.key === "Enter") registerLocalGguf();
            }}
            placeholder="/path/to/model.gguf"
            class="flex-1 bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white placeholder-white/30 focus:outline-none focus:border-nexus-yellow/50"
          />
          <button
            type="button"
            onclick={() => registerLocalGguf()}
            disabled={!localPathInput.trim() || isRegisteringLocal}
            class="px-4 py-2 text-xs font-mono uppercase tracking-wider bg-nexus-yellow/10 text-nexus-yellow border border-nexus-yellow/30 rounded hover:bg-nexus-yellow/20 disabled:opacity-50"
          >
            {isRegisteringLocal ? "Registering..." : "Register"}
          </button>
        </div>

        {#if legacyFiles.length > 0}
          <div class="mt-4 border border-yellow-400/20 bg-yellow-500/5 rounded p-3">
            <div class="text-xs font-mono text-yellow-200 mb-2">
              Found GGUF files in old Exo models path: {legacyRoot}
            </div>
            <div class="grid gap-2">
              {#each legacyFiles as file}
                <div
                  class="flex flex-col md:flex-row md:items-center justify-between gap-2 text-xs font-mono"
                >
                  <div class="min-w-0">
                    <div class="text-white/75 break-all">{file.path}</div>
                    <div class="text-white/35">
                      {formatBytes(file.size_bytes)} · {file.suggested_model_id}
                    </div>
                  </div>
                  <button
                    type="button"
                    onclick={() => registerLocalGguf(file.path)}
                    disabled={isRegisteringLocal}
                    class="self-start md:self-auto px-3 py-1.5 rounded border border-yellow-300/30 text-yellow-200 hover:bg-yellow-300/10 disabled:opacity-50"
                  >
                    Register
                  </button>
                </div>
              {/each}
            </div>
          </div>
        {/if}
      </div>

      <div class="text-xs font-mono uppercase tracking-wider text-white/45 mb-2">
        Download From Hugging Face
      </div>
      <div class="flex flex-col md:flex-row gap-2">
        <input
          type="text"
          bind:value={repoInput}
          onkeydown={(e) => {
            if (e.key === "Enter") listGgufFiles();
          }}
          placeholder="Hugging Face GGUF repo or URL"
          class="flex-1 bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white placeholder-white/30 focus:outline-none focus:border-nexus-yellow/50"
        />
        <button
          type="button"
          onclick={listGgufFiles}
          disabled={!repoInput.trim() || isListingFiles}
          class="px-4 py-2 text-xs font-mono uppercase tracking-wider bg-orange-500/10 text-orange-400 border border-orange-400/30 rounded hover:bg-orange-500/20 disabled:opacity-50"
        >
          {isListingFiles ? "Finding..." : "Find GGUFs"}
        </button>
      </div>

      {#if ggufFiles.length > 0}
        <div class="flex flex-col md:flex-row gap-2 mt-3">
          <select
            bind:value={selectedFile}
            class="flex-1 bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white focus:outline-none focus:border-nexus-yellow/50"
          >
            {#each ggufFiles as file}
              <option value={file.filename}>
                {file.filename} ({formatBytes(file.size_bytes)})
              </option>
            {/each}
          </select>
          <button
            type="button"
            onclick={startDownload}
            disabled={!selectedFile}
            class="px-4 py-2 text-xs font-mono uppercase tracking-wider bg-nexus-yellow/10 text-nexus-yellow border border-nexus-yellow/30 rounded hover:bg-nexus-yellow/20 disabled:opacity-50"
          >
            Download
          </button>
        </div>
      {/if}
    </section>

    {#if downloadJobs.length > 0}
      <section class="space-y-3 mb-8">
        {#each downloadJobs as job}
          <div class="border border-white/10 bg-black/20 rounded-lg p-4">
            <div class="flex items-start justify-between gap-4 mb-2">
              <div class="min-w-0">
                <div class="text-sm font-mono text-white truncate">
                  {job.filename || job.repo_id}
                </div>
                <div class="text-xs text-white/40 font-mono truncate">
                  {job.status}
                  {#if job.path} · {job.path}{/if}
                </div>
              </div>
              <div class="text-xs font-mono text-white/50">
                {formatBytes(job.downloaded_bytes)} / {formatBytes(job.total_bytes)}
              </div>
            </div>
            <div class="h-2 bg-white/10 rounded overflow-hidden">
              <div
                class="h-full bg-nexus-yellow transition-all"
                style="width: {job.status === 'completed'
                  ? 100
                  : jobPercentage(job)}%"
              ></div>
            </div>
            {#if job.error}
              <div class="text-xs text-red-400 font-mono mt-2 break-words">
                {job.error}
              </div>
            {/if}
          </div>
        {/each}
      </section>
    {/if}

    <section class="border border-white/10 bg-black/20 rounded-lg p-4 mb-8">
      <div class="flex flex-col md:flex-row md:items-start md:justify-between gap-3 mb-4">
        <div>
          <h2 class="text-sm font-mono uppercase tracking-wider text-white/70 mb-1">
            Run Local Model
          </h2>
          <p class="text-xs text-white/45">
            Launch GGUF models with llama.cpp presets. Custom args are appended to
            the selected preset.
          </p>
        </div>
        <button
          type="button"
          onclick={installLlamaCpp}
          class="self-start px-3 py-1.5 text-xs font-mono uppercase tracking-wider border border-nexus-yellow/30 text-nexus-yellow rounded hover:bg-nexus-yellow/10"
        >
          Install llama.cpp
        </button>
      </div>
      <div class="grid md:grid-cols-[220px_1fr] gap-3">
        <select
          bind:value={selectedPreset}
          onchange={() => models.forEach((model) => fetchRuntime(model.id))}
          class="bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white focus:outline-none focus:border-nexus-yellow/50"
        >
          {#each runtimePresets as preset}
            <option value={preset.id}>{preset.label}</option>
          {/each}
        </select>
        <input
          type="text"
          bind:value={customArgs}
          onblur={() => models.forEach((model) => fetchRuntime(model.id))}
          placeholder="Custom llama-server args, for example: --threads 8 --ctx-size 4096"
          class="bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white placeholder-white/30 focus:outline-none focus:border-nexus-yellow/50"
        />
      </div>
    </section>

    <section>
      <h2 class="text-sm font-mono uppercase tracking-wider text-white/70 mb-3">
        Downloaded GGUF Models
      </h2>
      {#if isLoadingModels}
        <div class="text-white/40 font-mono text-sm">Loading models...</div>
      {:else if models.length === 0}
        <div class="border border-white/10 rounded-lg p-6 text-white/45">
          No local GGUF models found.
        </div>
      {:else}
        <div class="grid gap-3">
          {#each models as model}
            {@const status = modelStatus(model)}
            {@const runtime = runtimeByModel[model.id]}
            {@const isBusy = busyModelIds.has(model.id)}
            <div class="border border-white/10 bg-black/20 rounded-lg p-4">
              <div class="flex flex-col md:flex-row md:items-start md:justify-between gap-3">
                <div class="min-w-0">
                  <h3 class="text-white font-mono text-sm truncate">
                    {model.name || model.id}
                  </h3>
                  <div class="text-xs text-white/45 font-mono mt-1 break-all">
                    {model.id}
                  </div>
                  {#if model.path}
                    <div class="text-xs text-white/35 font-mono mt-1 break-all">
                      {model.path}
                    </div>
                  {/if}
                  <div class="text-xs text-white/40 font-mono mt-1 break-words">
                    {runtime?.readiness_detail || status.detail}
                  </div>
                  {#if runtime?.command?.length}
                    <div class="mt-3 text-xs font-mono text-white/35 break-all">
                      {runtime.command.join(" ")}
                    </div>
                  {/if}
                  {#if runtime?.last_launch_error}
                    <div class="mt-2 text-xs font-mono text-red-300 break-words">
                      {runtime.last_launch_error}
                    </div>
                  {/if}
                </div>
                <div class="flex flex-wrap items-center gap-2 shrink-0 md:justify-end">
                  <span class="px-2 py-1 rounded text-xs font-mono {status.className}">
                    {runtime?.readiness === "launching"
                      ? "Launching"
                      : runtime?.running
                        ? "Running"
                        : status.label}
                  </span>
                  <span
                    class="px-2 py-1 rounded bg-white/10 text-white/60 text-xs font-mono"
                    >{modelSize(model)}</span
                  >
                  {#if runtime?.running || runningModelIds.has(model.id)}
                    <button
                      type="button"
                      onclick={() => stopModel(model.id)}
                      disabled={isBusy}
                      class="px-2 py-1 rounded border border-red-300/25 text-red-200 hover:bg-red-500/10 text-xs font-mono disabled:opacity-50"
                    >
                      {isBusy ? "Working" : "Stop"}
                    </button>
                  {:else}
                    <button
                      type="button"
                      onclick={() => runModel(model.id)}
                      disabled={isBusy || runtime?.runnable === false}
                      class="px-2 py-1 rounded border border-green-300/25 text-green-200 hover:bg-green-500/10 text-xs font-mono disabled:opacity-50"
                    >
                      {isBusy ? "Working" : "Start"}
                    </button>
                  {/if}
                  <button
                    type="button"
                    onclick={() => testModel(model.id)}
                    class="px-2 py-1 rounded border border-white/10 text-white/55 hover:text-nexus-yellow hover:border-nexus-yellow/30 text-xs font-mono"
                  >
                    Test
                  </button>
                  <button
                    type="button"
                    onclick={() => copy(model.id, "model id")}
                    class="px-2 py-1 rounded border border-white/10 text-white/55 hover:text-nexus-yellow hover:border-nexus-yellow/30 text-xs font-mono"
                  >
                    Copy ID
                  </button>
                  <button
                    type="button"
                    onclick={() => copy(curlForModel(model.id), "curl")}
                    class="px-2 py-1 rounded border border-white/10 text-white/55 hover:text-nexus-yellow hover:border-nexus-yellow/30 text-xs font-mono"
                  >
                    Copy curl
                  </button>
                  {#if runtime?.command?.length}
                    <button
                      type="button"
                      onclick={() => copy(runtime.command.join(" "), "launch command")}
                      class="px-2 py-1 rounded border border-white/10 text-white/55 hover:text-nexus-yellow hover:border-nexus-yellow/30 text-xs font-mono"
                    >
                      Copy command
                    </button>
                  {/if}
                </div>
              </div>
            </div>
          {/each}
        </div>
      {/if}
    </section>
  </main>
</div>
