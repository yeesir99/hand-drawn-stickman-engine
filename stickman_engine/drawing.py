"""Small SVG construction toolkit used by the character presets."""
from html import escape

STROKE = "#25282b"
SW = 4.2

def el(tag, **attrs):
    parts = []
    for key, value in attrs.items():
        if value is None:
            continue
        key = key.replace("_", "-")
        if isinstance(value, (int, float)):
            value = f"{value:g}"
        parts.append(f'{key}="{escape(str(value), quote=True)}"')
    return f"<{tag} {' '.join(parts)}/>"

def path(d, fill="none", stroke=STROKE, width=SW, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def group(content, extra=""):
    return f"<g {extra}>{content}</g>"

def line(x1, y1, x2, y2, color=STROKE, width=SW):
    return el("line", x1=x1, y1=y1, x2=x2, y2=y2, stroke=color, stroke_width=width, stroke_linecap="round")

def circle(cx, cy, r, fill, stroke=STROKE, width=SW):
    return el("circle", cx=cx, cy=cy, r=r, fill=fill, stroke=stroke, stroke_width=width)

def rect(x, y, w, h, rx, fill, stroke=STROKE, width=SW, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>'
