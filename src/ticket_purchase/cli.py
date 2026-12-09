import argparse
from importlib.metadata import version


def main() -> None:
    parser = argparse.ArgumentParser(description="Android 大麦购票自动化工具")
    parser.add_argument(
        "--version",
        action="version",
        version=version("ticket-purchase-automation"),
    )
    parser.parse_args()
    parser.print_help()
