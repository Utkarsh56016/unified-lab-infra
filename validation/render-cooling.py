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
    svg = header(360, 'Reference cooling',
                 'Three paired fan speed snapshots. Elapsed time between observations is unknown.',
                 'GPU handoff and native return · fan speed (RPM)')
    for i, sample in enumerate(samples):
        y = 94 + i*70
        svg.append(text(34, y, sample['phase'], 14, 600))
        svg.append(text(606, y, sample['receipt'], 11, 400, MUTED, 'end'))
        for fan, color, gradient in [(1, PRIMARY, 'violet'), (2, SECONDARY, 'orchid')]:
            v = int(sample[f'fan_{fan}_rpm'])
            row = y + 10 + (fan-1)*19
            svg.append(text(34, row+9, f'Fan {fan}', 11, 500, color))
            svg.extend(bar(108, row, v, 6000, 426, 9, gradient))
            svg.append(text(606, row+9, f'{v:,}', 14, 600, anchor='end'))
    for v in [0, 1500, 3000, 4500, 6000]:
        svg.append(text(108+v/6000*426, 296, f'{v:,}', 11, 400, MUTED, 'start' if v==0 else 'end' if v==6000 else 'middle'))
    svg.append(text(34, 324, 'Discrete readings · elapsed time unknown.', 12, 400, MUTED))
    svg.append(text(34, 340, 'Source: validation/cooling.csv', 10, 400, MUTED))
    finish(svg, ROOT / 'assets/charts/reference-cooling.svg')


if __name__ == '__main__':
    main()
