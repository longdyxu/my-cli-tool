"""Command-line interface for my-cli-tool."""

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="my-cli-tool",
        description="A command-line tool.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="my-cli-tool 0.1.0",
    )
    # TODO: add subcommands / options
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    _ = args  # TODO: implement behavior
    return 0
