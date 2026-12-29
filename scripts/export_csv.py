"""Generate the UTF-8 CSV export from the canonical JSON dataset."""

import csv
import json
from pathlib import Path


COLUMNS = (
    "id", "common_name", "hindi_name", "botanical_name", "family", "part_used",
    "forms", "virya", "vipaka", "storage", "source_url", "last_updated",
)
PROPERTY_COLUMNS = {"virya", "vipaka"}


def main():
    data_dir = Path(__file__).resolve().parents[1] / "data"
    herbs = json.loads((data_dir / "herbs.json").read_text(encoding="utf-8"))
    rows = []
    for herb in herbs:
        row = []
        for column in COLUMNS:
            fields = herb["ayurvedic_properties"] if column in PROPERTY_COLUMNS else herb
            value = fields[column]
            row.append(" | ".join(value) if isinstance(value, list) else value)
        rows.append(row)

    with (data_dir / "herbs.csv").open("w", encoding="utf-8", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(COLUMNS)
        writer.writerows(rows)


if __name__ == "__main__":
    main()
