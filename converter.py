import pandas as pd
import argparse
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def main():
    parser = argparse.ArgumentParser(description="CSV to Excel Converter")
    parser.add_argument("--input", default="sample.csv", help="Input CSV file")
    parser.add_argument("--output", default="output.xlsx", help="Output Excel file")
    args = parser.parse_args()

    try:
        df = pd.read_csv(args.input)
    except FileNotFoundError:
        logging.error(f"File not found: {args.input}")
        sys.exit(1)
    except Exception as e:
        logging.error(f"Error reading CSV: {e}")
        sys.exit(1)

    logging.info(f"Loaded {len(df)} rows from {args.input}")

    # Clean column names: lower, strip, replace space with _
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    logging.info(f"Columns: {list(df.columns)}")

    # Convert date column if present
    if "joindate" in df.columns:
        df["joindate"] = pd.to_datetime(df["joindate"], errors="coerce")

    # Fill missing values
    # Numbers -> 0, Text -> "Unknown", Dates stay empty
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(0)
        elif pd.api.types.is_datetime64_any_dtype(df[col]):
            pass
        else:
            df[col] = df[col].fillna("Unknown")

    logging.info(f"Missing values after cleaning: {df.isnull().sum().sum()}")

    try:
        df.to_excel(args.output, index=False)
        logging.info(f"Saved Excel file to {args.output}")
    except Exception as e:
        logging.error(f"Error saving Excel: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()