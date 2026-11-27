"""Command-line entry point for Research Gym."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="research-gym",
        description="Inspect the Research Gym installation and benchmark contracts.",
    )
    subparsers = parser.add_subparsers(dest="command")
    subparsers.add_parser("version", help="Print the installed version.")
    subparsers.add_parser("validate-contracts", help="Validate bundled JSON schemas.")
    return parser


def main() -> None:
    from research_gym import __version__

    parser = build_parser()
    args = parser.parse_args()

    if args.command == "version":
        print(__version__)
        return

    if args.command == "validate-contracts":
        from research_gym.contracts import validate_bundled_schemas

        validate_bundled_schemas()
        print("All bundled schemas are valid.")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
