"""Build a chat-format SFT sample from a raw scenario folder."""
# 运行方式： python .\scripts\build_processed_sample.py scenario_001
#           python .\scripts\build_processed_sample.py scenario_002

from __future__ import annotations

import argparse
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PROMPT = PROJECT_ROOT / "prompts" / "generate_red_plan_prompt.md"
DEFAULT_RAW_ROOT = PROJECT_ROOT / "data" / "raw"
DEFAULT_OUTPUT_ROOT = PROJECT_ROOT / "data" / "processed"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def build_user_content(input_card: str) -> str:
    return "请根据下面的场景输入卡生成红方方案。\n\n【场景输入卡】\n\n" + input_card


def build_sample(scenario_id: str, prompt_path: Path, input_path: Path, label_path: Path) -> dict:
    return {
        "scenario_id": scenario_id,
        "source_files": {
            "prompt": str(prompt_path.relative_to(PROJECT_ROOT)),
            "input": str(input_path.relative_to(PROJECT_ROOT)),
            "label": str(label_path.relative_to(PROJECT_ROOT)),
        },
        "messages": [
            {"role": "system", "content": read_text(prompt_path)},
            {"role": "user", "content": build_user_content(read_text(input_path))},
            {"role": "assistant", "content": read_text(label_path)},
        ],
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build a processed chat-format sample.")
    parser.add_argument("scenario_id", help="Scenario id, for example scenario_001.")
    parser.add_argument("--prompt", type=Path, default=DEFAULT_PROMPT, help="Path to prompt markdown.")
    parser.add_argument("--raw-root", type=Path, default=DEFAULT_RAW_ROOT, help="Path to raw data root.")
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUTPUT_ROOT, help="Path to processed data root.")
    parser.add_argument("--input", type=Path, help="Override path to input.md.")
    parser.add_argument("--label", type=Path, help="Override path to red_plan_label.md.")
    parser.add_argument("--output", type=Path, help="Override output JSON path.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    scenario_dir = args.raw_root / args.scenario_id

    input_path = args.input or scenario_dir / "input.md"
    label_path = args.label or scenario_dir / "red_plan_label.md"
    output_path = args.output or args.output_root / f"{args.scenario_id}.json"

    sample = build_sample(args.scenario_id, args.prompt, input_path, label_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(sample, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved processed sample to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

