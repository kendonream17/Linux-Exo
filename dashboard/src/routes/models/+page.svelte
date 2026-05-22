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

  let models = $state<LocalModel[]>([]);
  let isLoadingModels = $state(false);
  let repoInput = $state("");
  let ggufFiles = $state<GgufFile[]>([]);
  let selectedFile = $state("");
  let isListingFiles = $state(false);
  let downloadJobs = $state<DownloadJob[]>([]);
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

  async function copy(value: string, label: string) {
    await navigator.clipboard.writeText(value);
    addToast({ type: "success", message: `Copied ${label}` });
  }

  async function fetchModels() {
    isLoadingModels = true;
    try {
      const response = await fetch("/models");
      if (!response.ok) throw new Error(`Failed to load models: ${response.status}`);
      const data = await response.json();
      models = (data.data || []).filter(
        (model: LocalModel) => model.family === "gguf" && model.path,
      );
    } catch (error) {
      addToast({
        type: "error",
        message: error instanceof Error ? error.message : "Failed to load models",
      });
    } finally {
      isLoadingModels = false;
    }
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
    fetchModels();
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
        onclick={fetchModels}
        class="self-start md:self-auto px-3 py-2 text-xs font-mono uppercase tracking-wider border border-nexus-yellow/30 text-nexus-yellow rounded hover:bg-nexus-yellow/10"
      >
        Refresh
      </button>
    </div>

    <section class="border border-nexus-yellow/10 bg-black/20 rounded-lg p-4 mb-8">
      <h2 class="text-sm font-mono uppercase tracking-wider text-white/70 mb-3">
        Import GGUF
      </h2>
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
                </div>
                <div class="flex items-center gap-2 shrink-0">
                  <span
                    class="px-2 py-1 rounded bg-green-500/10 text-green-400 text-xs font-mono"
                    >{modelSize(model)}</span
                  >
                  <button
                    type="button"
                    onclick={() => copy(model.id, "model id")}
                    class="px-2 py-1 rounded border border-white/10 text-white/55 hover:text-nexus-yellow hover:border-nexus-yellow/30 text-xs font-mono"
                  >
                    Copy ID
                  </button>
                </div>
              </div>
            </div>
          {/each}
        </div>
      {/if}
    </section>
  </main>
</div>
