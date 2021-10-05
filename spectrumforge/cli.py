"""Basic CLI entry point for SpectrumForge."""

import argparse
import json
import sys

from .generator import generate_project


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a random solo project proposal."
    )
    parser.add_argument("--seed", type=int, help="Optional deterministic seed", default=None)
    args = parser.parse_args(argv)
    project = generate_project(seed=args.seed)
    print(json.dumps(project, indent=2))
    return 0


def cli():
    sys.exit(main())
