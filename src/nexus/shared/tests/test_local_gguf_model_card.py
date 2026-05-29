# pyright: reportMissingParameterType=false, reportUnknownParameterType=false, reportUnknownVariableType=false, reportUnknownMemberType=false
import pytest

from nexus.shared.models import model_cards
from nexus.shared.models.model_cards import ModelCard, ModelTask
from nexus.shared.types.common import ModelId


@pytest.mark.asyncio
async def test_model_card_load_falls_back_to_local_gguf(monkeypatch, tmp_path) -> None:
    model_dir = tmp_path / "local--tiny"
    model_dir.mkdir()
    gguf = model_dir / "tiny.Q4_K_M.gguf"
    gguf.write_bytes(b"gguf")

    model_cards.card_cache.cc.clear()
    monkeypatch.setattr(model_cards, "NEXUS_MODELS_DIRS", (tmp_path,))

    async def fail_fetch(model_id: ModelId) -> ModelCard:
        raise ValueError("No safetensors info found")

    async def no_save(self: ModelCard) -> None:
        return None

    monkeypatch.setattr(ModelCard, "fetch_from_hf", fail_fetch)
    monkeypatch.setattr(ModelCard, "save_to_custom_dir", no_save)

    card = await ModelCard.load(ModelId("local/tiny"))

    assert card.model_id == "local/tiny"
    assert card.storage_size.in_bytes == 4
    assert card.tasks == [ModelTask.TextGeneration]
    assert card.family == "gguf"


@pytest.mark.asyncio
async def test_card_cache_lists_local_gguf_models(monkeypatch, tmp_path) -> None:
    model_dir = tmp_path / "local--chat"
    model_dir.mkdir()
    (model_dir / "chat.Q4_K_M.gguf").write_bytes(b"gguf-model")

    model_cards.card_cache.cc.clear()
    monkeypatch.setattr(model_cards, "NEXUS_MODELS_DIRS", (tmp_path,))
    monkeypatch.setattr(model_cards, "_BUILTIN_CARD_DIRS", [])
    monkeypatch.setattr(model_cards, "_custom_cards_dir", tmp_path / "custom")

    cards = await model_cards.card_cache.list_all()

    card = next(c for c in cards if c.model_id == "local/chat")
    assert card.storage_size.in_bytes == len(b"gguf-model")
    assert card.family == "gguf"
    assert card.is_custom is True
