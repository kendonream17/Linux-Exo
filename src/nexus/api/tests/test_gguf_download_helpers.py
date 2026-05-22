import pytest

from nexus.api.main import API, _normalize_hf_repo_id, _safe_gguf_model_id
from nexus.api.types.api import DownloadGgufModelParams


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


@pytest.mark.asyncio
async def test_download_gguf_model_starts_job() -> None:
    api = object.__new__(API)
    api._gguf_download_jobs = {}  # pyright: ignore[reportPrivateUsage]
    api._tg = FakeTaskGroup()  # pyright: ignore[reportPrivateUsage]

    response = await api.download_gguf_model(
        DownloadGgufModelParams(
            repo_id="Qwen/Qwen2.5-1.5B-Instruct-GGUF",
            filename="qwen2.5-1.5b-instruct-q4_0.gguf",
        )
    )

    assert response.status == "pending"
    assert response.job_id in api._gguf_download_jobs  # pyright: ignore[reportPrivateUsage]
    job = api._gguf_download_jobs[response.job_id]  # pyright: ignore[reportPrivateUsage]
    assert job.repo_id == "Qwen/Qwen2.5-1.5B-Instruct-GGUF"
    assert job.filename == "qwen2.5-1.5b-instruct-q4_0.gguf"
    assert api._tg.calls  # pyright: ignore[reportPrivateUsage]
