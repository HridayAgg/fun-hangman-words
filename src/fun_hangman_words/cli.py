"""Command-line entry point for fun_hangman_words."""

import argparse
import sys
from typing import List, Optional

from fun_hangman_words import __version__, greet

def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    parser = argparse.ArgumentParser(
        prog="fun_hangman_words",
        description="Minimal CLI stub: prints a greeting.",
    )
    parser.add_argument("name", nargs="?", default="world", help="who to greet")
    parser.add_argument("--version", action="version", version=__version__)
    return parser

def main(argv: Optional[List[str]] = None) -> int:
    """Run the CLI and return an exit status."""
    args = build_parser().parse_args(argv)
    print(greet(args.name))
    return 0

if __name__ == "__main__":
    sys.exit(main())
