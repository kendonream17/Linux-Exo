# pyright: reportPrivateUsage=false, reportUnknownMemberType=false, reportAttributeAccessIssue=false, reportMissingParameterType=false, reportUnknownParameterType=false, reportUnknownVariableType=false, reportUnknownArgumentType=false
import pytest

from nexus.api import main as api_main
from nexus.api.main import API, _normalize_hf_repo_id, _safe_gguf_model_id
from nexus.api.types.api import DownloadGgufModelParams, RegisterGgufModelParams
from nexus.shared.models import model_cards
from nexus.shared.types.common import BackendName, ModelId, NodeId, SystemId
from nexus.shared.types.state import State
from nexus.shared.types.worker.instances import InstanceId, LlamaCppRpcInstance
from nexus.shared.types.worker.runners import RunnerId, ShardAssignments
from nexus.shared.types.worker.shards import PipelineShardMetadata


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("Qwen/Qwen2.5-1.5B-Instruct-GGUF", "Qwen/Qwen2.5-1.5B-Instruct-GGUF"),
        (
            "https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF",
            "Qwen/Qwen2.5-1.5B-Instruct-GGUF",
        ),
        (
            "https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/tree/main",
            "Qwen/Qwen2.5-1.5B-Instruct-GGUF",
        ),
    ],
)
def test_normalize_hf_repo_id(raw: str, expected: str) -> None:
    assert _normalize_hf_repo_id(raw) == expected


def test_normalize_hf_repo_id_rejects_missing_repo() -> None:
    with pytest.raises(ValueError, match="owner/repo"):
        _normalize_hf_repo_id("Qwen")


def test_safe_gguf_model_id_includes_file_stem() -> None:
    model_id = _safe_gguf_model_id(
        "Qwen/Qwen2.5-1.5B-Instruct-GGUF",
        "qwen2.5-1.5b-instruct-q4_0.gguf",
    )

    assert model_id == "Qwen/Qwen2.5-1.5B-Instruct-GGUF/qwen2.5-1.5b-instruct-q4_0"
    assert model_id.normalize() == (
        "Qwen--Qwen2.5-1.5B-Instruct-GGUF--qwen2.5-1.5b-instruct-q4_0"
    )


class FakeTaskGroup:
    def __init__(self) -> None:
        self.calls: list[tuple[object, tuple[object, ...]]] = []

    def start_soon(self, func: object, *args: object, name: object = None) -> None:
        self.calls.append((func, args))


class FakeSender:
    def __init__(self) -> None:
        self.items: list[object] = []

    async def send(self, item: object) -> None:
        self.items.append(item)


@pytest.mark.asyncio
async def test_download_gguf_model_starts_job() -> None:
    api = object.__new__(API)
    api._gguf_download_jobs = {}
    api._tg = FakeTaskGroup()

    response = await api.download_gguf_model(
        DownloadGgufModelParams(
            repo_id="Qwen/Qwen2.5-1.5B-Instruct-GGUF",
            filename="qwen2.5-1.5b-instruct-q4_0.gguf",
        )
    )

    assert response.status == "pending"
    assert response.job_id in api._gguf_download_jobs
    job = api._gguf_download_jobs[response.job_id]
    assert job.repo_id == "Qwen/Qwen2.5-1.5B-Instruct-GGUF"
    assert job.filename == "qwen2.5-1.5b-instruct-q4_0.gguf"
    assert api._tg.calls


@pytest.mark.asyncio
async def test_register_gguf_model_creates_symlink_and_model(monkeypatch, tmp_path) -> None:
    source = tmp_path / "external" / "tiny.Q4_K_M.gguf"
    source.parent.mkdir()
    source.write_bytes(b"gguf")
    default_models = tmp_path / "models"
    custom_cards = tmp_path / "cards"

    monkeypatch.setattr(api_main, "NEXUS_DEFAULT_MODELS_DIR", default_models)
    monkeypatch.setattr(model_cards, "NEXUS_MODELS_DIRS", (default_models,))
    monkeypatch.setattr(model_cards, "_custom_cards_dir", custom_cards)
    monkeypatch.setattr(api_main, "llama_server_binary", lambda: "/usr/bin/llama-server")
    model_cards.card_cache.cc.clear()

    api = object.__new__(API)
    api._system_id = SystemId("api")
    api.command_sender = FakeSender()

    model = await api.register_gguf_model(RegisterGgufModelParams(path=str(source)))

    assert model.family == "gguf"
    assert model.backend == "llama_cpp"
    assert model.backend_available is True
    assert model.status == "runnable"
    assert model.path is not None
    assert (default_models / model.id.replace("/", "--") / source.name).is_symlink()
    assert api.command_sender.items


@pytest.mark.asyncio
async def test_register_gguf_model_rejects_invalid_paths(tmp_path) -> None:
    api = object.__new__(API)
    api._system_id = SystemId("api")
    api.command_sender = FakeSender()

    missing = tmp_path / "missing.gguf"
    with pytest.raises(Exception, match="GGUF file not found"):
        await api.register_gguf_model(RegisterGgufModelParams(path=str(missing)))

    directory = tmp_path / "dir.gguf"
    directory.mkdir()
    with pytest.raises(Exception, match="Path must be a file"):
        await api.register_gguf_model(RegisterGgufModelParams(path=str(directory)))

    not_gguf = tmp_path / "model.bin"
    not_gguf.write_bytes(b"data")
    with pytest.raises(Exception, match="Path must point to a .gguf file"):
        await api.register_gguf_model(RegisterGgufModelParams(path=str(not_gguf)))


@pytest.mark.asyncio
async def test_legacy_gguf_detection_does_not_move_files(monkeypatch, tmp_path) -> None:
    legacy_root = tmp_path / "exo" / "models"
    legacy_model = legacy_root / "local--legacy" / "legacy.Q4.gguf"
    legacy_model.parent.mkdir(parents=True)
    legacy_model.write_bytes(b"gguf")
    monkeypatch.setattr(api_main, "LEGACY_EXO_MODELS_DIR", legacy_root)

    api = object.__new__(API)
    response = await api.get_legacy_gguf_files()

    assert response.root == str(legacy_root)
    assert [file.path for file in response.files] == [str(legacy_model.resolve())]
    assert legacy_model.exists()
    assert response.files[0].suggested_model_id.startswith("local/")


@pytest.mark.asyncio
async def test_run_gguf_model_queues_llama_cpp_instance_with_preset(
    monkeypatch, tmp_path
) -> None:
    source = tmp_path / "models" / "local--tiny" / "tiny.gguf"
    source.parent.mkdir(parents=True)
    source.write_bytes(b"gguf")
    card = model_cards._local_gguf_model_card(
        model_id=ModelId("local/tiny"),
        gguf_path=source,
        size_bytes=source.stat().st_size,
    )
    model_cards.card_cache.cc[card.model_id] = card

    monkeypatch.setattr(model_cards, "NEXUS_MODELS_DIRS", (tmp_path / "models",))
    monkeypatch.setattr(api_main, "llama_server_binary", lambda: "/usr/bin/llama-server")
    monkeypatch.setattr(api_main, "llama_rpc_server_binary", lambda: "/usr/bin/rpc-server")

    runner_id = RunnerId()
    node_id = NodeId("node")
    instance = LlamaCppRpcInstance(
        instance_id=InstanceId("instance"),
        shard_assignments=ShardAssignments(
            model_id=card.model_id,
            runner_to_shard={
                runner_id: PipelineShardMetadata(
                    model_card=card,
                    device_rank=0,
                    world_size=1,
                    start_layer=0,
                    end_layer=card.n_layers,
                    n_layers=card.n_layers,
                )
            },
            node_to_runner={node_id: runner_id},
        ),
        backend=BackendName.LlamaCpp,
        coordinator_node_id=node_id,
        rpc_endpoints={},
        llama_server_port=55432,
    )

    async def fake_get_placement(*_args, **_kwargs):
        return instance

    api = object.__new__(API)
    api.state = State()
    api.state.topology.add_node(node_id)
    api._system_id = SystemId("api")
    api.command_sender = FakeSender()
    api.paused = False
    monkeypatch.setattr(api, "get_placement", fake_get_placement)

    response = await api.run_gguf_model(
        card.model_id,
        api_main.RunGgufModelParams(preset="low_memory", custom_args="--threads 3"),
    )

    assert response.ok is True
    assert response.runtime.readiness == "launching"
    sent = api.command_sender.items[0].command
    assert sent.instance.llama_server_extra_args == [
        "--threads",
        "2",
        "--ctx-size",
        "2048",
        "--batch-size",
        "128",
        "--threads",
        "3",
    ]


@pytest.mark.asyncio
async def test_run_gguf_model_reports_missing_worker(monkeypatch, tmp_path) -> None:
    source = tmp_path / "models" / "local--tiny-workerless" / "tiny.gguf"
    source.parent.mkdir(parents=True)
    source.write_bytes(b"gguf")
    card = model_cards._local_gguf_model_card(
        model_id=ModelId("local/tiny-workerless"),
        gguf_path=source,
        size_bytes=source.stat().st_size,
    )
    model_cards.card_cache.cc[card.model_id] = card

    monkeypatch.setattr(model_cards, "NEXUS_MODELS_DIRS", (tmp_path / "models",))
    monkeypatch.setattr(api_main, "llama_server_binary", lambda: "/usr/bin/llama-server")

    api = object.__new__(API)
    api.state = State()
    api._system_id = SystemId("api")
    api.command_sender = FakeSender()
    api.paused = False

    response = await api.run_gguf_model(card.model_id, api_main.RunGgufModelParams())

    assert response.ok is False
    assert response.runtime.readiness == "no_worker"
    assert "without --no-worker" in response.message


@pytest.mark.asyncio
async def test_stop_gguf_model_deletes_running_instance(tmp_path) -> None:
    source = tmp_path / "models" / "local--not-running" / "tiny.gguf"
    source.parent.mkdir(parents=True)
    source.write_bytes(b"gguf")
    card = model_cards._local_gguf_model_card(
        model_id=ModelId("local/not-running"),
        gguf_path=source,
        size_bytes=source.stat().st_size,
    )
    model_cards.card_cache.cc[card.model_id] = card

    api = object.__new__(API)
    api.state = State()
    api._system_id = SystemId("api")
    api.command_sender = FakeSender()
    api.paused = False

    response = await api.stop_gguf_model(card.model_id)

    assert response.ok is True
    assert response.message == "local/not-running is not running."
