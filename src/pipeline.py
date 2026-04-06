from __future__ import annotations

import csv
from pathlib import Path

RAW_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "customers.csv"
CLEANED_PATH = Path(__file__).resolve().parents[1] / "data" / "cleaned" / "customers_cleaned.csv"
FEATURES_PATH = Path(__file__).resolve().parents[1] / "data" / "features" / "customer_features.csv"


def read_raw(path: Path = RAW_PATH) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def clean_rows(rows: list[dict[str, str]]) -> list[dict[str, float | int]]:
    cleaned: list[dict[str, float | int]] = []
    for row in rows:
        cleaned.append(
            {
                "customer_id": int(row["customer_id"]),
                "age": int(row["age"]),
                "monthly_spend": round(float(row["monthly_spend"]), 2),
                "tenure_months": int(row["tenure_months"]),
                "support_tickets": int(row["support_tickets"]),
                "churned": int(row["churned"]),
            }
        )
    return cleaned


def build_features(rows: list[dict[str, float | int]]) -> list[dict[str, float | int]]:
    output: list[dict[str, float | int]] = []
    for row in rows:
        spend = float(row["monthly_spend"])
        tenure = int(row["tenure_months"])
        tickets = int(row["support_tickets"])
        output.append(
            {
                "customer_id": int(row["customer_id"]),
                "age": int(row["age"]),
                "monthly_spend": spend,
                "tenure_months": tenure,
                "support_tickets": tickets,
                "tickets_per_month": round(tickets / max(tenure, 1), 4),
                "spend_per_month_tenure": round(spend / max(tenure, 1), 4),
                "churned": int(row["churned"]),
            }
        )
    return output


def write_csv(rows: list[dict[str, float | int]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        raise ValueError("Cannot write empty rows.")
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
