import argparse
from pathlib import Path

from . import parse
from .renderers import renderers


def parse_args():
    parser = argparse.ArgumentParser(prog="bis")
    parser.add_argument(
        "lists",
        type=lambda s: Path(s),
    )
    parser.add_argument(
        "format",
        choices=renderers.keys()
    )
    parser.add_argument(
        "--priorities",
        type=lambda s: Path(s),
    )
    return parser.parse_args()


def main():
    args = parse_args()
    bis_lists = parse.bis_lists(args.lists)
    if args.priorities:
        item_priorities = parse.priorities(args.priorities)
    else:
        item_priorities = {}
    renderers.get(args.format).render(bis_lists, item_priorities)


if __name__ == '__main__':
    main()
