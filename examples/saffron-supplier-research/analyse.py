"""Compare a dated supplier catalogue using only Python's standard library."""

from __future__ import annotations

import argparse
import csv
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent


def amount(value: str, row_id: str) -> Decimal:
    try:
        result = Decimal(value)
    except InvalidOperation as error:
        raise ValueError(f"{row_id}: invalid price") from error
    if not result.is_finite() or result <= 0:
        raise ValueError(f"{row_id}: prices must be finite and positive")
    return result


def compare(path: Path, current_label: str = "2026", older_label: str = "Older harvests") -> dict:
    if current_label == older_label:
        raise ValueError("Harvest labels must differ")
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"row_id", "grade", "specification", "harvest_label", "currency", "unit",
                    "price_type", "lower", "upper", "source_url", "captured_at"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("CSV is missing required catalogue fields")
        rows = list(reader)
    if not rows:
        raise ValueError("Catalogue is empty")

    seen = set()
    groups = {}
    for row in rows:
        row_id = row["row_id"]
        if not row_id or row_id in seen:
            raise ValueError("Every row needs a unique row_id")
        seen.add(row_id)
        lower = amount(row["lower"], row_id)
        upper = amount(row["upper"], row_id) if row["upper"] else None
        kind = row["price_type"]
        if kind not in {"above", "range", "single"}:
            raise ValueError(f"{row_id}: unknown price type")
        if kind == "above" and upper is not None:
            raise ValueError(f"{row_id}: an open-ended price must have no upper bound")
        if kind != "above" and (upper is None or upper < lower):
            raise ValueError(f"{row_id}: invalid closed price bounds")
        if kind == "single" and upper != lower:
            raise ValueError(f"{row_id}: a single price must have equal bounds")
        for field in ["grade", "currency", "unit", "source_url", "captured_at", "harvest_label"]:
            if not row[field]:
                raise ValueError(f"{row_id}: missing {field}")
        # Currency, unit, source and capture are part of the key. Never silently
        # compare different currencies, suppliers or capture dates.
        key = tuple(row[field] for field in ["grade", "specification", "currency", "unit", "source_url", "captured_at"])
        group = groups.setdefault(key, {})
        label = row["harvest_label"]
        if label in group:
            raise ValueError(f"{row_id}: ambiguous duplicate grade/harvest specification")
        group[label] = (row, lower, upper)

    pairs = []
    used = set()
    for key, group in groups.items():
        if current_label not in group or older_label not in group:
            continue
        current, low_current, high_current = group[current_label]
        older, low_older, high_older = group[older_label]
        if high_current is None or high_older is None:
            continue
        a = (low_current + high_current) / 2
        b = (low_older + high_older) / 2
        pairs.append({"grade": key[0], "specification": key[1], "currency": key[2], "unit": key[3],
                      "current_row": current["row_id"], "older_row": older["row_id"],
                      "current_midpoint": float(a), "older_midpoint": float(b),
                      "difference_aed_per_kg": float(a - b) if key[2:4] == ("AED", "kg") else None,
                      "midpoint_difference_percent": float(((a / b - 1) * 100).quantize(Decimal("0.000001")))})
        used.update([current["row_id"], older["row_id"]])
    return {"catalogue_rows": len(rows), "matched_pairs": pairs,
            "unmatched_row_ids": [row["row_id"] for row in rows if row["row_id"] not in used],
            "interpretation": "Descriptive comparison of listed offers from one supplier; not transactions or a market estimate."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=HERE / "data" / "catalogue.csv")
    args = parser.parse_args()
    try:
        print(json.dumps(compare(args.csv), ensure_ascii=False, indent=2))
    except (ValueError, OSError) as error:
        parser.exit(2, f"Catalogue comparison failed: {error}\n")
