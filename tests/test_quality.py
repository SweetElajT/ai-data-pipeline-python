from quality_checks import validate


def test_validate_passes_on_valid_data():
    rows = [
        {"customer_id": 1, "age": 30, "monthly_spend": 100.0, "tenure_months": 5, "support_tickets": 1, "churned": 0}
    ]
    errors = validate(rows)
    assert errors == []


def test_validate_detects_invalid_values():
    rows = [
        {"customer_id": 1, "age": 10, "monthly_spend": -2.0, "tenure_months": 5, "support_tickets": 1, "churned": 3}
    ]
    errors = validate(rows)
    assert len(errors) >= 3
