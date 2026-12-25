#!/usr/bin/env python3
"""Compare Chrome Web Store category monetization & 10k+ user rates (2026 snapshot).

Usage:
    python3 scripts/score_category.py
    python3 scripts/score_category.py productivity/communication
    python3 scripts/score_category.py --min-iap 8.0
"""
import csv
import pathlib
import sys

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "categories_2026.csv"


def load_rows():
    with DATA.open(newline="", encoding="utf-8") as f:
        rows = []
        for r in csv.DictReader(f):
            rows.append({
                "category": r["category"],
                "total": int(r["total_extensions"]),
                "iap": int(r["iap_extensions"]),
                "iap_pct": float(r["iap_pct"]),
                "u10k": int(r["users_10k_plus"]),
                "u10k_pct": float(r["users_10k_plus_pct"]),
                "u10k_iap": int(r["users_10k_plus_iap"]),
                "u10k_iap_pct": float(r["users_10k_plus_iap_pct"]),
            })
        return rows


def main():
    args = sys.argv[1:]
    rows = load_rows()

    if args and args[0] == "--min-iap" and len(args) >= 2:
        threshold = float(args[1])
        rows = [r for r in rows if r["iap_pct"] >= threshold]
    elif args and not args[0].startswith("-"):
        needle = args[0].lower()
        rows = [r for r in rows if needle in r["category"].lower()]
        if not rows:
            print(f"No category matched: {args[0]}", file=sys.stderr)
            sys.exit(1)

    print(f"{'Category':34s} {'Total':>8s} {'IAP %':>7s} {'10k+ %':>7s} {'10k+ IAP %':>11s}")
    print("-" * 72)
    for r in rows:
        print(
            f"{r['category']:34s} {r['total']:8,d} {r['iap_pct']:6.2f}% "
            f"{r['u10k_pct']:6.2f}% {r['u10k_iap_pct']:10.2f}%"
        )


if __name__ == "__main__":
    main()
