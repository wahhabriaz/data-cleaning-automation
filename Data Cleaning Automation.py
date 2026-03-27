import argparse
import pandas as pd
import numpy as np
from pathlib import Path
from config import QUESTION_LABELS, COLUMNS_TO_DROP
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT_FILE = BASE_DIR / "data" / "data.csv"
DEFAULT_OUTPUT_FILE = BASE_DIR / "output" / "cleaned_output.txt"


def generate_report(before_df, after_df, output_path, dropped_columns, duplicates_removed):
    report = {
        "rows_before": int(before_df.shape[0]),
        "rows_after": int(after_df.shape[0]),
        "columns_before": int(before_df.shape[1]),
        "columns_after": int(after_df.shape[1]),
        "dropped_columns": dropped_columns,
        "duplicates_removed": int(duplicates_removed),
        "missing_values_after_cleaning": int(after_df.isna().sum().sum()),
        "output_file": str(output_path)
    }

    report_file = Path(output_path).with_suffix(".json")
    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return report_file


def parse_args():
    parser = argparse.ArgumentParser(description="Clean survey CSV data.")
    parser.add_argument("--input", default=str(DEFAULT_INPUT_FILE), help="Path to input CSV")
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT_FILE), help="Path to output TXT")
    parser.add_argument("--remove-duplicates", action="store_true", help="Remove duplicate rows")
    return parser.parse_args()


def load_data(file_path):
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    logging.info(f"Loading CSV from {file_path}")
    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("Input CSV is empty.")

    logging.info(f"Loaded dataframe with shape {df.shape}")
    return df


def drop_unused_columns(df):
    existing_columns = [col for col in COLUMNS_TO_DROP if col in df.columns]
    cleaned_df = df.drop(columns=existing_columns)
    return cleaned_df, existing_columns


def remove_unwanted_rows(df):
    df = df.copy()
    if len(df.index) > 1:
        df.drop(df.index[[1]], inplace=True)
    return df


def replace_question_labels(df):
    df = df.copy()
    if df.empty:
        return df

    for key, value in QUESTION_LABELS.items():
        if key in df.columns:
            df.at[0, key] = value
    return df


def fill_missing_values(df):
    return df.fillna('')


def remove_duplicates(df, enabled=False):
    if not enabled:
        logging.info("Duplicate removal is disabled")
        return df, 0

    before_count = len(df)
    df = df.drop_duplicates()
    removed_count = before_count - len(df)

    logging.info(f"Removed {removed_count} duplicate rows")
    return df, removed_count


def save_data(df, output_file):
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    txt_output = output_file
    csv_output = output_file.with_suffix(".csv")

    np.savetxt(txt_output, df.values, fmt='%s', delimiter=';')
    df.to_csv(csv_output, index=False)

    return txt_output, csv_output


def main():
    args = parse_args()
    
    try:
        before_df = load_data(args.input)
        df, dropped_columns = drop_unused_columns(before_df)
        df = remove_unwanted_rows(df)
        df = replace_question_labels(df)
        df = fill_missing_values(df)
        df, duplicates_removed = remove_duplicates(df, args.remove_duplicates)

        txt_file, csv_file = save_data(df, args.output)
        report_file = generate_report(before_df, df, txt_file, dropped_columns, duplicates_removed)

        print(f"TXT output saved to: {txt_file}")
        print(f"CSV output saved to: {csv_file}")
        print(f"Summary report saved to: {report_file}")
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()