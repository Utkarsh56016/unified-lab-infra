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
    svg = header(520, 'Available memory',
                 'Five observed MemAvailable readings, grouped by separate physical and nested memory pools.',
                 'P3 reproduction · MemAvailable (MiB)')
    svg.append(text(28, 118, 'L0  /  PHYSICAL HOST', 13, 700, PRIMARY))
    svg.append(text(28, 316, 'L1  /  NESTED HOST', 13, 700, SECONDARY))
    for i, row in enumerate(rows):
        y = [145, 198, 251, 343, 396][i]
        value = int(row['available_mib'])
        svg.append(text(28, y, row['label'], 17, 500))
        svg.append(text(460, y, row['checkpoint'], 13, 400, MUTED, 'end'))
        svg.append(text(612, y, f'{value:,}', 19, 700, anchor='end'))
        svg.extend(bar(28, y+11, value, 12000, 584, 13, 'violet' if row['layer']=='L0' else 'orchid'))
    svg.append(f'<path d="M28 294 H612" stroke="{GRID}"/>')
    for v in [0, 3000, 6000, 9000, 12000]:
        x = 28 + v/12000*584
        svg.append(text(x, 452, f'{v:,}', 13, 400, MUTED, 'start' if v==0 else 'end' if v==12000 else 'middle'))
    svg.append(text(28, 483, 'Separate memory pools · snapshots, not a time series.', 15, 400, MUTED))
    svg.append(text(28, 502, 'Source: validation/p3-memory.csv', 12, 400, MUTED))
    finish(svg, ROOT / 'assets/charts/p3-memory.svg')


if __name__ == '__main__':
    main()
