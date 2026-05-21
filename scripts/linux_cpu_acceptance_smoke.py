#!/usr/bin/env python3
"""Linux CPU acceptance smoke: placement -> create -> chat completion."""

from __future__ import annotations

import argparse
import json
import time
from typing import Any

import requests


def _extract_instance_id(instance_payload: dict[str, Any]) -> str:
    ring = instance_payload.get("MlxRingInstance")
    if not isinstance(ring, dict):
        raise ValueError("Expected MlxRingInstance placement payload")
    instance_id = ring.get("instanceId")
    if not isinstance(instance_id, str) or not instance_id:
        raise ValueError("Placement payload missing instanceId")
    return instance_id


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:52415")
    parser.add_argument("--model", default="mlx-community/Qwen3-0.6B-4bit")
    parser.add_argument("--max-tokens", type=int, default=8)
    parser.add_argument("--wait-ready-seconds", type=int, default=30)
    args = parser.parse_args()

    base_url = args.base_url.rstrip("/")

    placement = requests.get(
        f"{base_url}/instance/placement",
        params={"model_id": args.model, "max_tokens": 64},
        timeout=30,
    )
    placement.raise_for_status()
    instance_payload = placement.json()
    instance_id = _extract_instance_id(instance_payload)
    print(f"placement_ok instance_id={instance_id}")

    create = requests.post(
        f"{base_url}/instance",
        json={"instance": instance_payload},
        timeout=30,
    )
    create.raise_for_status()
    print("create_ok")

    deadline = time.time() + args.wait_ready_seconds
    while time.time() < deadline:
        state = requests.get(f"{base_url}/state", timeout=20).text
        if "RunnerReady" in state:
            break
        time.sleep(1)
    else:
        raise TimeoutError("Timed out waiting for RunnerReady state")
    print("ready_ok")

    response = requests.post(
        f"{base_url}/v1/chat/completions",
        json={
            "model": args.model,
            "messages": [{"role": "user", "content": "Say linux-ok"}],
            "max_tokens": args.max_tokens,
            "temperature": 0,
            "stream": False,
        },
        timeout=180,
    )
    response.raise_for_status()
    body = response.text.strip()
    if not body:
        raise RuntimeError("Chat completion returned empty body")
    parsed = json.loads(body)
    content = (
        parsed.get("choices", [{}])[0]
        .get("message", {})
        .get("content", "")
    )
    print(f"chat_ok content={content!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
