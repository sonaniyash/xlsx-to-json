import argparse
import json
import os

import pandas as pd


def normalize_header(value):
    if pd.isna(value):
        return ""
    text = str(value).replace("\n", " ").strip()
    return " ".join(text.split())


def is_spacer_metric(metric):
    if not metric:
        return True
    lowered = metric.lower()
    return lowered in {"nan", "-"} or lowered.startswith("unnamed")


def detect_layout(df_raw):
    metric_row_idx = 1
    category_row_idx = 2
    data_start_idx = 7

    if len(df_raw) <= data_start_idx:
        raise ValueError("Sheet does not contain expected data rows.")

    return category_row_idx, metric_row_idx, data_start_idx


def convert_excel_to_json(input_file, output_file):
    df_raw = pd.read_excel(input_file, header=None)
    category_row_idx, metric_row_idx, data_start_idx = detect_layout(df_raw)

    categories = df_raw.iloc[category_row_idx].ffill()
    metrics = df_raw.iloc[metric_row_idx]
    data_rows = df_raw.iloc[data_start_idx:].copy()
    data_rows[0] = pd.to_datetime(data_rows[0], errors="coerce")

    output_data = []

    for _, row in data_rows.iterrows():
        date_value = row[0]
        if pd.isna(date_value):
            continue
        if date_value.year < 2000:
            continue

        entry = {
            "date": date_value.strftime("%Y-%m-%d"),
            "categories": {},
        }

        for idx in range(1, len(row)):
            category = normalize_header(categories[idx]) or "Uncategorized"
            metric = normalize_header(metrics[idx])

            if is_spacer_metric(metric):
                continue

            if category not in entry["categories"]:
                entry["categories"][category] = {}

            entry["categories"][category][metric] = row[idx] if pd.notna(row[idx]) else None

        output_data.append(entry)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(output_data, file, indent=2, ensure_ascii=False)

    print(f"Successfully converted {input_file} to {output_file}")
    print(f"Rows written: {len(output_data)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert scoreboard Excel into usable JSON.")
    parser.add_argument("--input", default="scoreboard_test.xlsx", help="Path to source xlsx file")
    parser.add_argument("--output", default="output.json", help="Path to output json file")
    args = parser.parse_args()

    if os.path.exists(args.input):
        convert_excel_to_json(args.input, args.output)
    else:
        print(f"Error: {args.input} not found.")