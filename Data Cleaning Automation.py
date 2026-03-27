import argparse
import pandas as pd
import numpy as np
from pathlib import Path
from config import QUESTION_LABELS, COLUMNS_TO_DROP

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT_FILE = BASE_DIR / "data" / "data.csv"
DEFAULT_OUTPUT_FILE = BASE_DIR / "output" / "cleaned_output.txt"

def parse_args():
    parser = argparse.ArgumentParser(description="Clean survey CSV data.")
    parser.add_argument("--input", default=str(DEFAULT_INPUT_FILE), help="Path to input CSV")
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT_FILE), help="Path to output TXT")
    return parser.parse_args()


def load_data(file_path):
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    df = pd.read_csv(file_path)
    if df.empty:
        raise ValueError("Input CSV is empty.")

    return df


def drop_unused_columns(df):
    existing_columns = [col for col in COLUMNS_TO_DROP if col in df.columns]
    return df.drop(columns=existing_columns)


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


def save_data(df, output_file):
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    np.savetxt(output_file, df.values, fmt='%s', delimiter=';')


def main():
    args = parse_args()

    try:
        df = load_data(args.input)
        df = drop_unused_columns(df)
        df = remove_unwanted_rows(df)
        df = replace_question_labels(df)
        df = fill_missing_values(df)

        print(df)
        save_data(df, args.output)
        print(f"Cleaned data saved to: {args.output}")

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()