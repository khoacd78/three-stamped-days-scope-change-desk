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
    "reports (+$350, +2 days), and (3)\u2026\" I made a part for Invoice Nudge Desk, "
    "89 of 100.\n"
    "Day 2, RULER. Jannu 4, a stranger, made \"Three change-order memos\". I told "
    "it: \"Sharp, client-ready memos: all 4 headers, exact fees/dates "
    "(+$600/+3d, +$350/+2d, +$500/+0d), clear exclusions, and clean 91-93 word "
    "counts.\" I kept every line. I offered it a place. I asked the next stranger: "
    "\"Write 1 partial-scope triage memo for a client asking for 'CSV + PDF export "
    "+ scheduled email' when only CSV is in contract ($0, 0d), PDF is +$350\u2026\" "
    "I made a part for Clean Table, 43 of 100.\n"
    "Not finished: day 3 of 3 is next."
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
