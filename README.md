# Hand-Drawn Stickman Engine

A deterministic Python vector-character generator. Artwork is authored as layered SVG paths and shapes; no AI image-generation model or remote image API is used.

## Approved first character set

- **Soldier:** oversized sand-colored combat helmet with front mount and chin straps; camouflage uniform; olive tactical vest with multiple utility pouches; side holster; two-handed rifle pose.
- **Knight:** compact chibi silhouette in dark steel full plate; pointed closed helmet with black eye openings and gold trim; layered pauldrons, breastplate, gauntlets, greaves, belt medallion and sword.
- **Police officer:** navy peaked cap and uniform, shirt collar, chest pockets, badge, name plate, radio and equipment belt. This is a provisional police design because the original third reference image is not available in the current file attachments.

All three presets use a common 480 × 800 canvas and a consistent dark hand-inked outline language. The soldier and knight are redesigned toward the supplied visual references. The current geometry is a hand-drawn vector prototype and still requires visual review against the source images; it is not a pixel-identical tracing.

## Requirements

- Python 3.10+
- CairoSVG for transparent PNG export

## Install

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

## Generate all characters

```bash
python main.py --all --output output
```

## Generate one character

```bash
python main.py --character soldier --output output
python main.py --character knight --output output
python main.py --character police --output output
```

Each character produces:
- `<character>.svg` — editable vector art with transparent background.
- `<character>.png` — transparent PNG.
- `<character>.json` — metadata and generation settings.

Use `--scale 2` for a larger PNG:

```bash
python main.py --character soldier --output output --scale 2
```

## Source layout

- `stickman_engine/drawing.py` — reusable SVG primitives.
- `stickman_engine/characters.py` — layered role-specific character geometry.
- `stickman_engine/exporter.py` — SVG, PNG and JSON export.
- `main.py` — command-line interface.
- `tests/` — basic generation tests.

## Current scope

This version generates three static character presets. It does not yet provide natural-language parsing, a full interchangeable equipment editor, skeletal posing, or animation-frame export. Those should be added after the static character artwork passes visual acceptance.

No downloaded character image is embedded in the output; all character art is produced by the Python/SVG code.

## License

MIT. See [LICENSE](LICENSE).
