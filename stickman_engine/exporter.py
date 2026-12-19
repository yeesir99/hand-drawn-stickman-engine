"""Export character artwork to SVG, transparent PNG and JSON metadata."""
import json
from pathlib import Path
import cairosvg
from .characters import W, H, PRESETS

def render_svg(name: str) -> str:
    if name not in PRESETS:
        raise ValueError(f"Unknown character '{name}'. Choose from: {', '.join(PRESETS)}")
    artwork = PRESETS[name]()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>{name.title()} — Hand-Drawn Stickman</title>
<desc>Layered, hand-authored vector cartoon character with transparent background.</desc>
{artwork}
</svg>'''

def export_character(name: str, output: str | Path, scale: float = 1.0):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    svg = render_svg(name)
    svg_path = output / f"{name}.svg"
    png_path = output / f"{name}.png"
    json_path = output / f"{name}.json"
    svg_path.write_text(svg, encoding="utf-8")
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=str(png_path),
                     output_width=int(W * scale), output_height=int(H * scale))
    metadata = {
        "name": name,
        "style": "Detailed Hand-Drawn Cartoon Stickman",
        "canvas": {"width": W, "height": H},
        "scale": scale,
        "background": "transparent",
        "format": ["svg", "png"],
        "generator": "hand-drawn-stickman-engine"
    }
    json_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    return svg_path, png_path, json_path
