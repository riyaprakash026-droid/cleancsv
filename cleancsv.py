
import csv
import argparse
from pathlib import Path


def clean_csv(input_file):
    """Clean a CSV file and save a cleaned copy."""

    input_path = Path(input_file)

    if not input_path.exists():
        print(f"Error: File not found: {input_file}")
        return

    output_path = input_path.with_name(
        f"{input_path.stem}_cleaned.csv"
    )

    try:
        with open(input_path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file)
            rows = list(reader)

        if not rows:
            print("Error: The CSV file is empty.")
            return

        header = [cell.strip() for cell in rows[0]]
        cleaned_rows = []
        seen = set()

        empty_rows = 0
        duplicate_rows = 0

        for row in rows[1:]:
            row = [cell.strip() for cell in row]

            if not any(row):
                empty_rows += 1
                continue

            row_key = tuple(row)

            if row_key in seen:
                duplicate_rows += 1
                continue

            seen.add(row_key)
            cleaned_rows.append(row)

        with open(output_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(cleaned_rows)

        missing_cells = sum(
            cell == ""
            for row in cleaned_rows
            for cell in row
        )

        print("\nCleanCSV Report")
        print("----------------------")
        print(f"Original data rows: {len(rows) - 1}")
        print(f"Empty rows removed: {empty_rows}")
        print(f"Duplicate rows removed: {duplicate_rows}")
        print(f"Missing cells remaining: {missing_cells}")
        print(f"Cleaned file saved: {output_path}")

    except (OSError, csv.Error, UnicodeError) as error:
        print(f"Error processing CSV: {error}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="A simple CSV cleaning tool."
    )

    parser.add_argument(
        "file",
        help="Path to the CSV file you want to clean"
    )

    args = parser.parse_args()
    clean_csv(args.file)
