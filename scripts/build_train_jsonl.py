"""Build a JSONL training file from processed scenario samples."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT_ROOT = PROJECT_ROOT / "data" / "processed"
DEFAULT_OUTPUT = DEFAULT_INPUT_ROOT / "train.jsonl"


def load_sample(path: Path) -> dict:
    sample = json.loads(path.read_text(encoding="utf-8"))
    if "messages" not in sample:
        raise ValueError(f"Missing messages field: {path}")
    return {
        "scenario_id": sample.get("scenario_id", path.stem),
        "messages": sample["messages"],
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build train.jsonl from processed scenario JSON files.")
    parser.add_argument("--input-root", type=Path, default=DEFAULT_INPUT_ROOT, help="Directory containing scenario_*.json.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Output JSONL path.")
    parser.add_argument(
        "--pattern",
        default="scenario_*.json",
        help="Glob pattern for processed samples. Defaults to scenario_*.json.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    sample_paths = sorted(args.input_root.glob(args.pattern))
    if not sample_paths:
        raise FileNotFoundError(f"No samples found under {args.input_root} with pattern {args.pattern}")

    rows = [load_sample(path) for path in sample_paths]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as file:
        for row in rows:
            file.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"Saved {len(rows)} training samples to: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
