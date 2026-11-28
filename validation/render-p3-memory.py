"""Render the labelled, zero-baseline P3 MemAvailable snapshots."""

import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    with (ROOT / "validation/p3-memory.csv").open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 271" role="img" aria-labelledby="title desc">',
        '<title id="title">P3 available memory snapshots</title>',
        '<desc id="desc">Five labelled Linux MemAvailable readings. L0 and L1 are distinct hosts.</desc>',
        '<rect width="620" height="271" rx="8" fill="#f8fafc"/>',
        '<g fill="#263443" font-family="system-ui,sans-serif" font-size="14">',
        '<text x="20" y="29" font-size="19" font-weight="650">P3 available memory</text>',
        '<text x="20" y="52">MemAvailable in MiB · snapshots, separate memory pools</text>',
    ]
    for index, row in enumerate(rows):
        y = 75 + 33 * index + (12 if row["layer"] == "L1" else 0)
        value = int(row["available_mib"])
        assert 0 <= value <= 12000
        width = round(value / 12000 * 306, 2)
        label = escape(f'{row["layer"]} · {row["label"]}')
        color = "#47627a" if row["layer"] == "L0" else "#23746d"
        svg.extend([
            f'<text x="20" y="{y + 13}">{label}</text>',
            f'<rect x="205" y="{y}" width="306" height="16" rx="3" fill="#e1e8ed"/>',
            f'<rect x="205" y="{y}" width="{width}" height="16" rx="3" fill="{color}"/>',
            f'<text x="527" y="{y + 13}">{value}</text>',
        ])
    svg += ['<text x="205" y="255" font-size="12">0</text>',
            '<text x="511" y="255" text-anchor="end" font-size="12">12000 MiB</text>',
            "</g>", "</svg>"]
    (ROOT / "assets/charts/p3-memory.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
