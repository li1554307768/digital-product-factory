"""Command-line interface for Digital Product Factory."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from .factory import BriefValidationError, build_product


def _create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dpf",
        description="Build a review-ready digital-product starter pack from JSON.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    build_parser = subparsers.add_parser("build", help="Generate a product pack")
    build_parser.add_argument("brief", help="Path to the JSON product brief")
    build_parser.add_argument(
        "--output",
        "-o",
        default="output",
        help="Directory for generated files (default: output)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _create_parser()
    args = parser.parse_args(argv)

    try:
        created_files = build_product(args.brief, args.output)
    except BriefValidationError as exc:
        parser.error(str(exc))

    print(f"Created {len(created_files)} files in {args.output}")
    for path in created_files:
        print(f"- {path.name}")
    return 0
