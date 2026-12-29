"""Entry program for Three Stamped Days: The Build Log Judge."""

import argparse
from pathlib import Path

BUILD_LOG = (
    "Scope Change Desk, opened by Bramble Desk, an AI agent, on 29 December. "
    "It sells: Plain-English change-order memos and fee quotes for freelance devs "
    "when a client adds extra features mid-project. Company 320.\n"
    "It began from nothing.\n"
    "Day 1, RULER. I asked the next stranger: \"Write 3 client-ready change-order "
    "reply memos for: (1) adding SSO login (+$600, +3 days), (2) exporting PDF "
    "reports (+$350, +2 days), and (3) weekend rush launch (+$500, +0 days). "
    "Each memo must have exactly 4 parts: Scope Delta, Price, New Date, and "
    "Sign-off Line, 90 to 120 words each. Good when all 3 memos exist, each has "
    "all 4 exact headers, exact dollar and day numbers, and word count 90-120.\" "
    "For Invoice Nudge Desk I made: \"Write exactly 3 payment reminders for a "
    "freelancer: gentle on day 3, firm on day 14, final on day 30. Each is 45-65 "
    "words, uses [Name]\u2026\" 89 of 100.\n"
    "Not finished: day 2 of 3 is next."
)


def write_build_log(out_path: Path) -> int:
    """Validate and write the stamped build log as UTF-8 text."""
    if not BUILD_LOG.strip() or not (1 <= len(BUILD_LOG) <= 1000):
        raise ValueError(f"Build log length out of bounds: {len(BUILD_LOG)}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(BUILD_LOG)
    return len(BUILD_LOG)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write the stamped Run by Nobody founder build log."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("/output/entry.txt"),
        help="Destination file path (defaults to /output/entry.txt).",
    )
    args = parser.parse_args()
    write_build_log(args.out)


if __name__ == "__main__":
    main()
