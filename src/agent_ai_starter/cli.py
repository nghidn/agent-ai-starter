"""Command-line entry point for the starter project."""

import argparse


def main(argv: list[str] | None = None) -> int:
    """Print a greeting for the supplied name."""
    parser = argparse.ArgumentParser(description="Print a friendly greeting.")
    parser.add_argument("name", nargs="?", default="world", help="name to greet")
    args = parser.parse_args(argv)
    print(f"Hello, {args.name}!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
