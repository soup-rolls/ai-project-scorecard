#!/usr/bin/env python3
"""Calculate weighted AI project score from 0-10 dimension scores."""

from __future__ import annotations

import argparse
import json
import sys

WEIGHTS = {
    "pain": 12,
    "payment": 12,
    "gap": 12,
    "acquisition": 12,
    "delivery": 10,
    "ai": 10,
    "data": 8,
    "differentiation": 8,
    "market": 6,
    "revenue": 6,
    "risk": 4,
}


def verdict(score: float) -> str:
    if score >= 80:
        return "strong candidate"
    if score >= 70:
        return "promising; validate weakest dimension"
    if score >= 60:
        return "weak; test only if very cheap"
    return "reject"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument(
        "--scores",
        help="JSON object with 0-10 scores, e.g. '{\"pain\":8,\"payment\":7,...}'",
    )
    source.add_argument("--file", help="Path to a JSON file with 0-10 scores.")
    args = parser.parse_args()

    try:
        raw = open(args.file, encoding="utf-8-sig").read() if args.file else args.scores
        scores = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(f"Invalid JSON: {exc}", file=sys.stderr)
        return 2

    missing = [key for key in WEIGHTS if key not in scores]
    extra = [key for key in scores if key not in WEIGHTS]
    if missing:
        print(f"Missing scores: {', '.join(missing)}", file=sys.stderr)
        return 2
    if extra:
        print(f"Unknown score keys: {', '.join(extra)}", file=sys.stderr)
        return 2

    rows = []
    total = 0.0
    for key, weight in WEIGHTS.items():
        value = float(scores[key])
        if value < 0 or value > 10:
            print(f"{key} must be between 0 and 10", file=sys.stderr)
            return 2
        weighted = value * weight / 10
        total += weighted
        rows.append({"dimension": key, "score": value, "weight": weight, "weighted": round(weighted, 2)})

    print(json.dumps({"total": round(total, 2), "verdict": verdict(total), "rows": rows}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
