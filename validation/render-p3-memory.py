"""Render the five observed P3 MemAvailable snapshots; no interpolation."""
import csv
from pathlib import Path
from chart_theme import header, text, bar, finish, PRIMARY, SECONDARY, MUTED, GRID

ROOT = Path(__file__).resolve().parents[1]


def main():
    with (ROOT / 'validation/p3-memory.csv').open(newline='', encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream))
    if [r['layer'] for r in rows] != ['L0'] * 3 + ['L1'] * 2:
        raise ValueError('unexpected observation inventory')
    svg = header(402, 'Available memory',
                 'Five observed MemAvailable readings, grouped by separate physical and nested memory pools.',
                 'P3 reproduction · MemAvailable (MiB)')
    svg.append(text(34, 94, 'L0  /  PHYSICAL HOST', 11, 600, PRIMARY))
    svg.append(text(34, 245, 'L1  /  NESTED HOST', 11, 600, SECONDARY))
    for i, row in enumerate(rows):
        y = [115, 155, 195, 266, 306][i]
        value = int(row['available_mib'])
        svg.append(text(34, y, row['label'], 14, 400))
        svg.append(text(462, y, row['checkpoint'], 11, 400, MUTED, 'end'))
        svg.append(text(606, y, f'{value:,}', 14, 600, anchor='end'))
        svg.extend(bar(34, y+8, value, 12000, 572, 9, 'violet' if row['layer']=='L0' else 'orchid'))
    svg.append(f'<path d="M34 225 H606" stroke="{GRID}"/>')
    for v in [0, 3000, 6000, 9000, 12000]:
        x = 34 + v/12000*572
        svg.append(text(x, 340, f'{v:,}', 11, 400, MUTED, 'start' if v==0 else 'end' if v==12000 else 'middle'))
    svg.append(text(34, 367, 'Separate memory pools · snapshots, not a time series.', 12, 400, MUTED))
    svg.append(text(34, 383, 'Source: validation/p3-memory.csv', 10, 400, MUTED))
    finish(svg, ROOT / 'assets/charts/p3-memory.svg')


if __name__ == '__main__':
    main()
