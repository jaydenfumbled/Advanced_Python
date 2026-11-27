"""
Assignment 06: CSV to JSON Converter

Reads data from a CSV file, converts every row into a labelled record (dictionary)
and writes the result to a .json file.

Two lines do almost all the work:
    data = list(csv.DictReader(f))
    json.dump(data, out_file, indent=4)
"""

import csv
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def read_csv(path):
    """Read a CSV file and return a list of dictionaries (one per row)."""
    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_json(data, path):
    """Write a list of dictionaries to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def convert_csv_to_json(csv_path, json_path):
    """Read the CSV, write the JSON, and return the number of rows converted."""
    data = read_csv(csv_path)
    write_json(data, json_path)
    return len(data)


if __name__ == "__main__":
    input_file = os.path.join(BASE_DIR, "students.csv")
    output_file = os.path.join(BASE_DIR, "students.json")

    # Show the raw CSV first so it can be compared with the output
    print("Raw CSV content:")
    with open(input_file, "r", encoding="utf-8") as f:
        print(f.read())

    count = convert_csv_to_json(input_file, output_file)
    print(f"Converted {count} rows from '{os.path.basename(input_file)}' "
          f"to '{os.path.basename(output_file)}'\n")

    # Re-open the JSON file to confirm it worked
    print("JSON file content:")
    with open(output_file, "r", encoding="utf-8") as f:
        print(f.read())

    # Read the JSON back and print one student's name
    with open(output_file, "r", encoding="utf-8") as f:
        students = json.load(f)
    print(f"\nFirst student's name read back from JSON: {students[0]['name']}")
