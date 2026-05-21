import pytest

from exo.api.adapters import chat_completions
from exo.api.adapters.chat_completions import chat_request_to_text_generation
from exo.api.types.api import ChatCompletionRequest


@pytest.mark.asyncio
async def test_linux_chat_defaults_disable_thinking_and_limit_tokens(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(chat_completions.sys, "platform", "linux")
    request = ChatCompletionRequest(
        model="mlx-community/Qwen3-0.6B-4bit",
        messages=[{"role": "user", "content": "hello"}],
    )

    params = await chat_request_to_text_generation(request)

    assert params.enable_thinking is False
    assert params.reasoning_effort == "none"
    assert params.max_output_tokens == 16


@pytest.mark.asyncio
async def test_explicit_thinking_settings_are_preserved_on_linux(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(chat_completions.sys, "platform", "linux")
    request = ChatCompletionRequest(
        model="mlx-community/Qwen3-0.6B-4bit",
        messages=[{"role": "user", "content": "hello"}],
        enable_thinking=True,
        max_tokens=12,
    )

    params = await chat_request_to_text_generation(request)

    assert params.enable_thinking is True
    assert params.reasoning_effort == "medium"
    assert params.max_output_tokens == 12
