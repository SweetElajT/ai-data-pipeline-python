from pipeline import CLEANED_PATH, FEATURES_PATH, build_features, clean_rows, read_raw, write_csv
from quality_checks import validate, write_quality_report


def main() -> None:
    raw_rows = read_raw()
    cleaned = clean_rows(raw_rows)
    errors = validate(cleaned)
    report_path = write_quality_report(errors, row_count=len(cleaned))
    if errors:
        raise RuntimeError(f"Data quality failed. See report: {report_path}")

    features = build_features(cleaned)
    write_csv(cleaned, CLEANED_PATH)
    write_csv(features, FEATURES_PATH)
    print(f"Saved cleaned data to: {CLEANED_PATH}")
    print(f"Saved features to: {FEATURES_PATH}")
    print(f"Saved quality report to: {report_path}")


if __name__ == "__main__":
    main()
