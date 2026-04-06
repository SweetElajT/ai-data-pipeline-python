from __future__ import annotations

from collections import Counter
from pathlib import Path


REPORT_PATH = Path(__file__).resolve().parents[1] / "reports" / "quality_report.txt"


def validate(rows: list[dict[str, float | int]]) -> list[str]:
    errors: list[str] = []
    ids = [int(row["customer_id"]) for row in rows]
    duplicates = [key for key, count in Counter(ids).items() if count > 1]
    if duplicates:
        errors.append(f"Duplicate customer_id values: {duplicates}")

    for row in rows:
        cid = int(row["customer_id"])
        age = int(row["age"])
        spend = float(row["monthly_spend"])
        churned = int(row["churned"])
        if age < 18 or age > 100:
            errors.append(f"Invalid age for customer_id={cid}: {age}")
        if spend < 0:
            errors.append(f"Negative monthly_spend for customer_id={cid}: {spend}")
        if churned not in (0, 1):
            errors.append(f"Invalid churned value for customer_id={cid}: {churned}")
    return errors


def write_quality_report(errors: list[str], row_count: int) -> Path:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    status = "PASS" if not errors else "FAIL"
    lines = [f"status={status}", f"rows={row_count}", "errors:"]
    if errors:
        lines.extend(errors)
    else:
        lines.append("none")
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return REPORT_PATH
