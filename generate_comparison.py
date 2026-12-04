#!/usr/bin/env python3
"""Generate Markdown comparison tables for XMR and BTC swaps.

Reads data/services.csv (standard library only, no network calls) and
prints two tables: BTC to XMR and XMR to BTC.

Rules enforced here, from METHODOLOGY.md:
- A fee is shown only when fee_published, fee_source, and
  fee_checked_date are all filled. Otherwise: Source required.
- A time estimate is shown only when est_time_basis is filled.
  Otherwise: Source required.
- Direction support marked unverified is shown as Unverified,
  never upgraded to yes.
"""

import argparse
import csv
import sys
from pathlib import Path

DEFAULT_DATA = Path(__file__).parent / "data" / "services.csv"


def fee_cell(row):
    fee = (row.get("fee_published") or "").strip()
    source = (row.get("fee_source") or "").strip()
    checked = (row.get("fee_checked_date") or "").strip()
    if fee and source and checked:
        return f"{fee} (source: {source}, checked {checked})"
    return "Source required"


def time_cell(row):
    basis = (row.get("est_time_basis") or "").strip()
    return basis if basis else "Source required"


def table(rows, direction_field, title):
    lines = [
        f"## {title}",
        "",
        "| Service | Domain | Custody | Route | Fee | Estimated time basis | Verification behaviour |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        support = (row.get(direction_field) or "").strip().lower()
        marker = "yes" if support == "yes" else "Unverified"
        lines.append(
            "| {service} ({marker}) | {domain} | {custody} | {route} | {fee} | {time} | {verification} |".format(
                service=(row.get("service") or "").strip(),
                marker=marker,
                domain=(row.get("domain") or "").strip() or "Not recorded",
                custody=(row.get("custody") or "").strip(),
                route=(row.get("route") or "").strip(),
                fee=fee_cell(row),
                time=time_cell(row),
                verification=(row.get("verification_behaviour") or "").strip(),
            )
        )
    lines.append("")
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default=str(DEFAULT_DATA), help="Path to services.csv")
    parser.add_argument("--output", default="", help="Write to this file instead of stdout")
    parser.add_argument(
        "--include-unverified",
        action="store_true",
        help="Also list rows whose direction support is unverified (default: confirmed rows only, plus an unverified section)",
    )
    args = parser.parse_args()

    with open(args.data, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    out = [
        "# XMR and BTC swap comparison",
        "",
        "Generated from data/services.csv. See METHODOLOGY.md for how fees,",
        "times, routes, and custody are defined. Blank source data is shown",
        "as Source required. We do not invent fees, times, or rates.",
        "",
    ]

    for direction_field, title in (
        ("btc_xmr_supported", "BTC to XMR"),
        ("xmr_btc_supported", "XMR to BTC"),
    ):
        confirmed = [r for r in rows if (r.get(direction_field) or "").strip().lower() == "yes"]
        unverified = [r for r in rows if (r.get(direction_field) or "").strip().lower() == "unverified"]
        out.extend(table(confirmed, direction_field, f"{title}: confirmed in the dataset"))
        if args.include_unverified or unverified:
            out.extend(table(unverified, direction_field, f"{title}: direction unverified, source required"))
        out.append(
            "Rows marked no for this direction, and contrast rows with no native XMR route, "
            "are omitted from this table and stay visible in data/services.csv."
        )
        out.append("")

    text = "\n".join(out)
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
