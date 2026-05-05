"""Generate a red-side plan from a blue situation card.

This script calls an OpenAI-compatible chat completions API, such as vLLM's
OpenAI server, and saves the model response as a markdown file.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = PROJECT_ROOT / "config" / "model_api.json"
DEFAULT_PROMPT = PROJECT_ROOT / "prompts" / "blue_to_red_plan_prompt.md"
DEFAULT_BLUE_CARD = PROJECT_ROOT / "examples" / "scenario_001_blue_situation.md"
DEFAULT_OUTPUT = PROJECT_ROOT / "data" / "raw" / "scenario_001_red_plan_model.md"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_config(path: Path) -> dict:
    if not path.exists():
        example = PROJECT_ROOT / "config" / "model_api.example.json"
        raise FileNotFoundError(
            f"Config file not found: {path}\n"
            f"Create it from: {example}\n"
            "Then fill in base_url, model, and api_key if your server requires one."
        )

    config = json.loads(path.read_text(encoding="utf-8"))
    config["api_key"] = os.environ.get("MODEL_API_KEY", config.get("api_key", "EMPTY"))
    return config


def build_messages(system_prompt: str, blue_card: str) -> list[dict[str, str]]:
    user_content = (
        "请根据下面的蓝方态势卡生成红方方案。\n\n"
        "【蓝方态势卡】\n\n"
        f"{blue_card}"
    )
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_content},
    ]


def chat_completion(config: dict, messages: list[dict[str, str]]) -> str:
    base_url = str(config["base_url"]).rstrip("/")
    endpoint = f"{base_url}/chat/completions"
    payload = {
        "model": config["model"],
        "messages": messages,
        "temperature": config.get("temperature", 0.2),
        "max_tokens": config.get("max_tokens", 4096),
    }

    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {config.get('api_key', 'EMPTY')}",
    }
    request = urllib.request.Request(endpoint, data=body, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(request, timeout=int(config.get("timeout", 120))) as response:
            response_body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Model API returned HTTP {exc.code}: {error_body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Could not reach model API at {endpoint}: {exc}") from exc

    data = json.loads(response_body)
    try:
        return data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError(f"Unexpected API response shape: {response_body}") from exc


def write_output(path: Path, content: str, prompt_path: Path, blue_card_path: Path, model: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    wrapped = (
        f"<!-- generated_by: scripts/generate_red_plan.py -->\n"
        f"<!-- model: {model} -->\n"
        f"<!-- prompt: {prompt_path.relative_to(PROJECT_ROOT)} -->\n"
        f"<!-- blue_card: {blue_card_path.relative_to(PROJECT_ROOT)} -->\n\n"
        f"{content}\n"
    )
    path.write_text(wrapped, encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a red-side plan from a blue situation card.")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG, help="Path to model API config JSON.")
    parser.add_argument("--prompt", type=Path, default=DEFAULT_PROMPT, help="Path to prompt markdown.")
    parser.add_argument("--blue-card", type=Path, default=DEFAULT_BLUE_CARD, help="Path to blue situation card.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Path to save model output.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Build the request input and print a preview without calling the model API.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    config = load_config(args.config)
    system_prompt = read_text(args.prompt)
    blue_card = read_text(args.blue_card)
    messages = build_messages(system_prompt, blue_card)

    if args.dry_run:
        preview = {
            "model": config["model"],
            "prompt": str(args.prompt),
            "blue_card": str(args.blue_card),
            "output": str(args.output),
            "messages": messages,
        }
        print(json.dumps(preview, ensure_ascii=False, indent=2))
        return 0

    content = chat_completion(config, messages)
    write_output(args.output, content, args.prompt, args.blue_card, config["model"])
    print(f"Saved model output to: {args.output}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)

