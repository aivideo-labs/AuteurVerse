#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from framework.dispatcher import run_evaluation, write_results


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run evaluation modules on input tasks.")
    parser.add_argument(
        "--input",
        required=True,
        help="Path to evaluation input JSON (see schemas/eval_input.schema.json).",
    )
    parser.add_argument(
        "--output-dir",
        default="results",
        help="Directory to write result artifacts.",
    )
    parser.add_argument(
        "--modules",
        default="vbench,fcb",
        help="Comma-separated module names (e.g., vbench,fcb).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=7,
        help="Seed for deterministic stub scoring.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path = Path(args.input)
    payload = json.loads(input_path.read_text())
    modules = [name.strip() for name in args.modules.split(",") if name.strip()]
    results = run_evaluation(payload, modules, args.seed)
    output_path = write_results(results, Path(args.output_dir))
    print(f"Wrote results to {output_path}")


if __name__ == "__main__":
    main()
