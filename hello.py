"""Simple hello script with subroutines, a small computation, and an optional GUI."""

import argparse
from datetime import datetime
from gui import run_gui


def format_greeting(name: str, year: int) -> str:
    """Return a friendly greeting message."""
    current_year = datetime.now().year
    years_running = current_year - year
    return f"Hello, {name}! This repo has been running for {years_running} year(s)."


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Hello world demo.")
    parser.add_argument(
        "--gui",
        action="store_true",
        help="Launch the GUI window after printing the greeting.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    name = "world"
    started_year = 2026
    message = format_greeting(name, started_year)
    print(message)
    if args.gui:
        run_gui(message)


if __name__ == "__main__":
    main()
