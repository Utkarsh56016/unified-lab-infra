"""Shared purple SVG presentation tokens for the validation figures."""
from html import escape

WIDTH = 640
INK = "#25143D"
MUTED = "#66547D"
GRID = "#E3D8F4"
TRACK = "#F0E8FB"
PRIMARY = "#7130CF"
SECONDARY = "#A32ABF"


def text(x, y, value, size=14, weight=400, color=INK, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="{anchor}">{escape(str(value))}</text>')


def header(height, title, description, subtitle):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="desc">{escape(description)}</desc>',
        '<defs>',
        '<linearGradient id="violet"><stop stop-color="#5420AF"/><stop offset="1" stop-color="#8B47E8"/></linearGradient>',
        '<linearGradient id="orchid"><stop stop-color="#8123B6"/><stop offset="1" stop-color="#C64ED7"/></linearGradient>',
        '</defs>',
        f'<rect x="1" y="1" width="638" height="{height-2}" rx="16" fill="#FCFAFF" stroke="{GRID}" stroke-width="1.5"/>',
        '<g font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">',
        text(34, 26, "UNIFIED LAB  /  VALIDATION", 10, 600, PRIMARY),
        text(34, 49, title, 20, 600),
        text(34, 68, subtitle, 13, 400, MUTED),
    ]


def bar(x, y, value, maximum, span, height, gradient):
    if not 0 <= value <= maximum:
        raise ValueError("observation outside chart scale")
    width = round(value / maximum * span, 3)
    return [
        f'<rect x="{x}" y="{y}" width="{span}" height="{height}" rx="{height/2}" fill="{TRACK}"/>',
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{min(height/2, width/2)}" fill="url(#{gradient})"/>',
    ]


def finish(svg, path):
    path.write_text("\n".join(svg + ["</g>", "</svg>"]) + "\n", encoding="utf-8")
