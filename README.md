# Hand-Drawn Stickman Engine

A deterministic, Python-based vector character generator. It creates consistent hand-drawn cartoon stickman characters without AI image generation.

## First prototype

Included character presets:
- **Soldier** — steel helmet, slate-blue uniform, webbing, backpack and rifle silhouette.
- **Knight** — articulated plate armor, helmet, pauldrons, belt and sword.
- **Police officer** — peaked cap, navy uniform, badge, radio and utility belt.

The visual system uses a shared oversized-head / compact-body proportion, dark slightly irregular outlines, muted flat colors and restrained cel shading. Clothing and equipment are drawn as separate SVG layers so the design can be extended.

## Requirements

- Python 3.10+
- CairoSVG (for transparent PNG export)

## Install

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Generate the three presets

```bash
python main.py --all --output output
```

## Generate one character

```bash
python main.py --character soldier --output output
python main.py --character knight --output output
python main.py --character police --output output
```

Each generated character produces:
- `<character>.svg` — editable vector artwork with a transparent background.
- `<character>.png` — transparent PNG render.
- `<character>.json` — character metadata and the generation settings.

Use `--scale 2` to increase PNG output resolution:

```bash
python main.py --character soldier --output output --scale 2
```

## Architecture

- `stickman_engine/drawing.py`: SVG primitives and reusable drawing helpers.
- `stickman_engine/characters.py`: role-specific layered character construction.
- `stickman_engine/exporter.py`: SVG, PNG and JSON export.
- `main.py`: command-line interface.

All artwork is generated from hand-authored SVG paths and shapes. No diffusion model, image API or external asset download is used.

## Current prototype scope

This is the first runnable art-and-export prototype, not yet a natural-language parser or a full skeletal animation editor. The three presets share a consistent coordinate system and reusable drawing primitives. The next extension points are configurable clothing/equipment inventories, pose parameters, reusable skeleton joints and animation frame export.

## License

MIT. See [LICENSE](LICENSE).
