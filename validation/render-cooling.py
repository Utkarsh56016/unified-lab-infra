"""Render paired fan readings from the reference station, without interpolation."""
import csv
from pathlib import Path
from chart_theme import header, text, bar, finish, PRIMARY, SECONDARY, MUTED, GRID

ROOT = Path(__file__).resolve().parents[1]


def main():
    with (ROOT / 'validation/cooling.csv').open(newline='', encoding='utf-8') as stream:
        samples = list(csv.DictReader(stream))
    if len(samples) != 3:
        raise ValueError('unexpected observation inventory')
    svg = header(455, 'Reference cooling',
                 'Three paired fan speed snapshots. Elapsed time between observations is unknown.',
                 'GPU handoff and native return · fan speed (RPM)')
    for i, sample in enumerate(samples):
        y = 124 + i*91
        svg.append(text(28, y, sample['phase'], 18, 600))
        svg.append(text(612, y, sample['receipt'], 13, 500, MUTED, 'end'))
        for fan, color, gradient in [(1, PRIMARY, 'violet'), (2, SECONDARY, 'orchid')]:
            v = int(sample[f'fan_{fan}_rpm'])
            row = y + 12 + (fan-1)*25
            svg.append(text(28, row+13, f'Fan {fan}', 15, 600, color))
            svg.extend(bar(100, row, v, 6000, 438, 16, gradient))
            svg.append(text(612, row+13, f'{v:,}', 17, 700, anchor='end'))
    for v in [0, 1500, 3000, 4500, 6000]:
        svg.append(text(100+v/6000*438, 397, f'{v:,}', 13, 400, MUTED, 'start' if v==0 else 'end' if v==6000 else 'middle'))
    svg.append(text(28, 426, 'Discrete readings · elapsed time unknown.', 15, 400, MUTED))
    svg.append(text(28, 444, 'Source: validation/cooling.csv', 12, 400, MUTED))
    finish(svg, ROOT / 'assets/charts/reference-cooling.svg')


if __name__ == '__main__':
    main()
