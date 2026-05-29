# pyright: reportArgumentType=false
import pytest

from nexus.api.adapters import chat_completions
from nexus.api.adapters.chat_completions import chat_request_to_text_generation
from nexus.api.types.api import ChatCompletionRequest


@pytest.mark.asyncio
async def test_linux_chat_defaults_disable_thinking_and_use_practical_token_limit(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(chat_completions.sys, "platform", "linux")
    monkeypatch.delenv("NEXUS_DEFAULT_MAX_OUTPUT_TOKENS", raising=False)
    request = ChatCompletionRequest(
        model="mlx-community/Qwen3-0.6B-4bit",
        messages=[{"role": "user", "content": "hello"}],
    )

    params = await chat_request_to_text_generation(request)

    assert params.enable_thinking is False
    assert params.reasoning_effort == "none"
    assert params.max_output_tokens == 1024


@pytest.mark.asyncio
async def test_linux_default_token_limit_can_be_overridden(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(chat_completions.sys, "platform", "linux")
    monkeypatch.setenv("NEXUS_DEFAULT_MAX_OUTPUT_TOKENS", "2048")
    request = ChatCompletionRequest(
        model="local/my-model",
        messages=[{"role": "user", "content": "hello"}],
    )

    params = await chat_request_to_text_generation(request)

    assert params.max_output_tokens == 2048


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


@pytest.mark.asyncio
async def test_generation_controls_map_to_task_params(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(chat_completions.sys, "platform", "linux")
    request = ChatCompletionRequest(
        model="local/my-model",
        messages=[{"role": "user", "content": "hello"}],
        max_tokens=256,
        temperature=0.2,
        top_p=0.8,
        top_k=40,
        min_p=0.05,
        repetition_penalty=1.1,
        presence_penalty=0.2,
        frequency_penalty=0.3,
    )

    params = await chat_request_to_text_generation(request)

    assert params.max_output_tokens == 256
    assert params.temperature == 0.2
    assert params.top_p == 0.8
    assert params.top_k == 40
    assert params.min_p == 0.05
    assert params.repetition_penalty == 1.1
    assert params.presence_penalty == 0.2
    assert params.frequency_penalty == 0.3
