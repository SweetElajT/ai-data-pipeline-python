from pipeline import build_features, clean_rows, read_raw


def test_clean_rows_parses_numeric_fields():
    raw = [{"customer_id": "1", "age": "31", "monthly_spend": "22.3", "tenure_months": "8", "support_tickets": "2", "churned": "0"}]
    cleaned = clean_rows(raw)
    assert isinstance(cleaned[0]["age"], int)
    assert isinstance(cleaned[0]["monthly_spend"], float)


def test_feature_engineering_adds_derived_columns():
    raw_rows = read_raw()
    cleaned = clean_rows(raw_rows)
    features = build_features(cleaned)
    assert "tickets_per_month" in features[0]
    assert "spend_per_month_tenure" in features[0]
