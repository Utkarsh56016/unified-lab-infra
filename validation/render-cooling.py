"""Render a grouped bar chart from sanitized reference-station observations."""

import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 640, 252
LEFT, SPAN, MAX_RPM = 186, 400, 6000


def main():
    with (ROOT / "validation/cooling.csv").open(newline="", encoding="utf-8") as stream:
        samples = list(csv.DictReader(stream))
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}"'
        ' role="img" aria-labelledby="title desc">',
        '<title id="title">Observed fan speeds during GPU handoff and return</title>',
        '<desc id="desc">Three separate snapshots on the reference station. '
        'Bars are paired readings; elapsed time between observations is unknown.</desc>',
        '<rect width="100%" height="100%" rx="8" fill="#f8fafc"/>',
        '<g font-family="system-ui, sans-serif" font-size="12" fill="#263443">',
        '<text x="18" y="26" font-size="17" font-weight="600">Reference station fan speeds</text>',
        '<rect x="18" y="41" width="12" height="12" fill="#47627a"/>',
        '<text x="36" y="51">Fan 1</text>',
        '<rect x="90" y="41" width="12" height="12" fill="#23746d"/>',
        '<text x="108" y="51">Fan 2</text>',
    ]
    for rpm in range(0, MAX_RPM + 1, 1500):
        x = LEFT + rpm * SPAN // MAX_RPM
        svg.append(f'<path d="M{x} 65 V216" stroke="#cbd5e1"/>')
        svg.append(f'<text x="{x}" y="234" text-anchor="middle">{rpm}</text>')
    svg.append('<text x="615" y="234">RPM</text>')
    for index, sample in enumerate(samples):
        y = 70 + index * 50
        label = escape(sample["phase"])
        svg.append(f'<text x="18" y="{y + 18}">{label}</text>')
        for fan, color in [(1, "#47627a"), (2, "#23746d")]:
            rpm = int(sample[f"fan_{fan}_rpm"])
            width = round(rpm * SPAN / MAX_RPM, 2)
            row = y + (fan - 1) * 18
            svg.append(f'<rect x="{LEFT}" y="{row}" width="{width}" height="13"'
                       f' rx="2" fill="{color}"/>')
            svg.append(f'<text x="{LEFT + width + 5}" y="{row + 11}">{rpm}</text>')
    svg.extend(["</g>", "</svg>"])
    (ROOT / "assets/charts/reference-cooling.svg").write_text(
        "\n".join(svg) + "\n", encoding="utf-8",
    )


if __name__ == "__main__":
    main()
