<script lang="ts">
  import { browser } from "$app/environment";
  import { fade } from "svelte/transition";
  import HeaderNav from "$lib/components/HeaderNav.svelte";
  import { addToast } from "$lib/stores/toast.svelte";
  import { onMount } from "svelte";

  type LocalModel = {
    id: string;
    name?: string;
    family?: string;
    status?: string;
  };

  type StudioResult = {
    output: string;
    running: boolean;
    error: string;
    elapsedMs: number;
    tokens: number;
    tokensPerSecond: number;
  };

  const presetKey = "nexus.modelStudio.presets.v1";

  let models = $state<LocalModel[]>([]);
  let selectedModel = $state("");
  let compareModel = $state("");
  let systemPrompt = $state("You are a concise local assistant.");
  let prompt = $state("Say OK and name the model you are running on.");
  let temperature = $state(0.2);
  let topP = $state(0.9);
  let maxTokens = $state(128);
  let contextSize = $state(2048);
  let primary = $state<StudioResult>(emptyResult());
  let comparison = $state<StudioResult>(emptyResult());

  function emptyResult(): StudioResult {
    return {
      output: "",
      running: false,
      error: "",
      elapsedMs: 0,
      tokens: 0,
      tokensPerSecond: 0,
    };
  }

  function savePreset() {
    if (!browser) return;
    localStorage.setItem(
      presetKey,
      JSON.stringify({
        systemPrompt,
        temperature,
        topP,
        maxTokens,
        contextSize,
      }),
    );
    addToast({ type: "success", message: "Saved studio preset" });
  }

  function loadPreset() {
    if (!browser) return;
    const raw = localStorage.getItem(presetKey);
    if (!raw) return;
    try {
      const data = JSON.parse(raw);
      systemPrompt = data.systemPrompt || systemPrompt;
      temperature = Number(data.temperature ?? temperature);
      topP = Number(data.topP ?? topP);
      maxTokens = Number(data.maxTokens ?? maxTokens);
      contextSize = Number(data.contextSize ?? contextSize);
    } catch {
      // Ignore stale local settings.
    }
  }

  async function fetchModels() {
    const response = await fetch("/models");
    if (!response.ok) throw new Error(`Failed to load models: ${response.status}`);
    const data = await response.json();
    models = (data.data || []).filter((model: LocalModel) => model.family === "gguf");
    const urlModel = browser
      ? new URL(window.location.href).searchParams.get("model")
      : "";
    selectedModel = urlModel || models[0]?.id || "";
    compareModel = models.find((model) => model.id !== selectedModel)?.id || "";
  }

  function estimateTokens(text: string): number {
    return Math.max(1, Math.round(text.trim().split(/\s+/).filter(Boolean).length * 1.3));
  }

  async function runCompletion(modelId: string, target: "primary" | "comparison") {
    if (!modelId || !prompt.trim()) return;
    const started = performance.now();
    const result = emptyResult();
    result.running = true;
    if (target === "primary") primary = result;
    else comparison = result;

    try {
      const response = await fetch("/v1/chat/completions", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          model: modelId,
          messages: [
            ...(systemPrompt.trim()
              ? [{ role: "system", content: systemPrompt.trim() }]
              : []),
            { role: "user", content: prompt.trim() },
          ],
          temperature,
          top_p: topP,
          max_tokens: maxTokens,
          stream: true,
        }),
      });
      if (!response.ok || !response.body) {
        throw new Error(await response.text());
      }
      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let buffer = "";
      while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        buffer += decoder.decode(value, { stream: true });
        const lines = buffer.split("\n");
        buffer = lines.pop() || "";
        for (const line of lines) {
          if (!line.startsWith("data: ")) continue;
          const data = line.slice(6).trim();
          if (data === "[DONE]") continue;
          const payload = JSON.parse(data);
          const delta = payload.choices?.[0]?.delta?.content || "";
          if (!delta) continue;
          result.output += delta;
          result.elapsedMs = performance.now() - started;
          result.tokens = estimateTokens(result.output);
          result.tokensPerSecond = result.tokens / Math.max(result.elapsedMs / 1000, 0.1);
          if (target === "primary") primary = { ...result };
          else comparison = { ...result };
        }
      }
    } catch (error) {
      result.error = error instanceof Error ? error.message : "Generation failed";
    } finally {
      result.running = false;
      result.elapsedMs = performance.now() - started;
      result.tokens = estimateTokens(result.output);
      result.tokensPerSecond = result.tokens / Math.max(result.elapsedMs / 1000, 0.1);
      if (target === "primary") primary = { ...result };
      else comparison = { ...result };
    }
  }

  async function runBoth() {
    await Promise.all([
      runCompletion(selectedModel, "primary"),
      compareModel ? runCompletion(compareModel, "comparison") : Promise.resolve(),
    ]);
  }

  onMount(async () => {
    loadPreset();
    try {
      await fetchModels();
    } catch (error) {
      addToast({
        type: "error",
        message: error instanceof Error ? error.message : "Failed to load models",
      });
    }
  });
</script>

<div class="min-h-screen bg-nexus-dark-gray flex flex-col">
  <HeaderNav showHome={true} />

  <main class="flex-1 max-w-6xl mx-auto w-full px-4 md:px-6 py-8" in:fade={{ duration: 200 }}>
    <div class="flex flex-col md:flex-row md:items-end md:justify-between gap-4 mb-6">
      <div>
        <h1 class="text-white text-xl md:text-2xl font-semibold tracking-wide mb-2">
          Model Studio
        </h1>
        <p class="text-nexus-light-gray/60 text-sm">
          Test local GGUF models, compare outputs, and tune runtime parameters.
        </p>
      </div>
      <div class="flex gap-2">
        <button
          type="button"
          onclick={savePreset}
          class="px-3 py-2 text-xs font-mono uppercase tracking-wider border border-white/10 text-white/60 rounded hover:text-nexus-yellow hover:border-nexus-yellow/30"
        >
          Save Preset
        </button>
        <button
          type="button"
          onclick={runBoth}
          disabled={!selectedModel || primary.running || comparison.running}
          class="px-3 py-2 text-xs font-mono uppercase tracking-wider bg-nexus-yellow/10 text-nexus-yellow border border-nexus-yellow/30 rounded hover:bg-nexus-yellow/20 disabled:opacity-50"
        >
          {primary.running || comparison.running ? "Running..." : "Run"}
        </button>
      </div>
    </div>

    <section class="grid lg:grid-cols-[360px_1fr] gap-4">
      <div class="border border-white/10 bg-black/20 rounded-lg p-4 space-y-4">
        <label class="block">
          <span class="block text-xs font-mono uppercase tracking-wider text-white/45 mb-1">Primary model</span>
          <select bind:value={selectedModel} class="w-full bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white">
            {#each models as model}
              <option value={model.id}>{model.name || model.id}</option>
            {/each}
          </select>
        </label>
        <label class="block">
          <span class="block text-xs font-mono uppercase tracking-wider text-white/45 mb-1">Compare model</span>
          <select bind:value={compareModel} class="w-full bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white">
            <option value="">None</option>
            {#each models as model}
              <option value={model.id}>{model.name || model.id}</option>
            {/each}
          </select>
        </label>
        <label class="block">
          <span class="block text-xs font-mono uppercase tracking-wider text-white/45 mb-1">System prompt</span>
          <textarea bind:value={systemPrompt} rows="3" class="w-full bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm text-white"></textarea>
        </label>
        <label class="block">
          <span class="block text-xs font-mono uppercase tracking-wider text-white/45 mb-1">Prompt</span>
          <textarea bind:value={prompt} rows="6" class="w-full bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm text-white"></textarea>
        </label>
        <div class="grid grid-cols-2 gap-3">
          <label class="block">
            <span class="block text-xs font-mono text-white/45 mb-1">Temperature</span>
            <input type="number" min="0" max="2" step="0.1" bind:value={temperature} class="w-full bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white" />
          </label>
          <label class="block">
            <span class="block text-xs font-mono text-white/45 mb-1">Top P</span>
            <input type="number" min="0" max="1" step="0.05" bind:value={topP} class="w-full bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white" />
          </label>
          <label class="block">
            <span class="block text-xs font-mono text-white/45 mb-1">Max tokens</span>
            <input type="number" min="1" max="8192" step="1" bind:value={maxTokens} class="w-full bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white" />
          </label>
          <label class="block">
            <span class="block text-xs font-mono text-white/45 mb-1">Context</span>
            <input type="number" min="512" max="131072" step="512" bind:value={contextSize} class="w-full bg-nexus-black/60 border border-white/10 rounded px-3 py-2 text-sm font-mono text-white" />
          </label>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4">
        {#each [{ label: "Primary", model: selectedModel, result: primary }, { label: "Compare", model: compareModel, result: comparison }] as panel}
          <div class="border border-white/10 bg-black/20 rounded-lg p-4 min-h-[420px] flex flex-col">
            <div class="flex items-start justify-between gap-3 mb-3">
              <div class="min-w-0">
                <div class="text-sm font-mono text-white">{panel.label}</div>
                <div class="text-xs font-mono text-white/40 truncate">{panel.model || "No model selected"}</div>
              </div>
              <div class="text-right text-xs font-mono text-white/45">
                <div>{(panel.result.elapsedMs / 1000).toFixed(2)}s</div>
                <div>{panel.result.tokensPerSecond.toFixed(1)} tok/s</div>
              </div>
            </div>
            {#if panel.result.error}
              <div class="text-xs font-mono text-red-300 break-words">{panel.result.error}</div>
            {:else}
              <pre class="flex-1 whitespace-pre-wrap text-sm text-white/80 font-sans leading-relaxed">{panel.result.output || (panel.result.running ? "Streaming..." : "No output yet.")}</pre>
            {/if}
          </div>
        {/each}
      </div>
    </section>
  </main>
</div>
