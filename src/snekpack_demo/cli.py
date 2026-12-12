"""Command line interface for :mod:`snekpack_demo`."""

import click

__all__ = [
    "main",
]


@click.command()
def main() -> None:
    """CLI for snekpack_demo."""


if __name__ == "__main__":
    main()
