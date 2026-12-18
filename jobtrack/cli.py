"""Command-line entry point for JobTrack."""

import argparse

from jobtrack.db import initialize_database


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="jobtrack",
        description="管理本地求职投递记录。",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("init", help="初始化本地数据库")
    return parser


def main() -> None:
    args = build_parser().parse_args()

    if args.command == "init":
        db_path = initialize_database()
        print(f"数据库已初始化：{db_path}")


if __name__ == "__main__":
    main()
