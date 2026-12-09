# CleanCSV 🧹

A simple, beginner-friendly Python tool to clean, validate and analyse CSV files.

## About

CleanCSV is an open-source command-line tool designed to make basic CSV data cleaning easier. It helps users remove duplicate records, eliminate empty rows, clean unnecessary whitespace and identify missing values.

## Features

- Remove duplicate rows.
- Remove completely empty rows.
- Trim unnecessary whitespace.
- Identify missing cells.
- Generate a cleaning summary.
- Save cleaned data into a separate CSV file.
- Preserve the original input file.

## Requirements

- Python 3.8 or later.
- No external Python packages required.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/riyaprakash026-droid/cleancsv.git
```

Navigate into the project folder:

```bash
cd cleancsv
```

## Usage

Run CleanCSV using:

```bash
python cleancsv.py sample.csv
```

Replace `sample.csv` with the path to your own CSV file.

The tool generates a new file with `_cleaned` added to its name.

For example:

`sample.csv` → `sample_cleaned.csv`

## Cleaning Report

CleanCSV reports:

- Number of original data rows.
- Empty rows removed.
- Duplicate rows removed.
- Missing cells remaining.
- Location of the cleaned output file.

## Project Status

CleanCSV is an early-stage open-source project. New features, improvements and contributions are welcome.

## Contributing

Contributions, suggestions, bug reports and feedback are welcome.

Please open an issue or submit a pull request.

## Licence

This project is intended to be released under the MIT Licence. See the LICENSE file once added.
