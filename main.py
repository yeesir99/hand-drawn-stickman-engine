"""Command-line entry point."""
import argparse
from stickman_engine.characters import PRESETS
from stickman_engine.exporter import export_character

def main():
    parser = argparse.ArgumentParser(
        description="Generate detailed hand-drawn cartoon stickman characters."
    )
    parser.add_argument("--character", choices=sorted(PRESETS), help="Character preset to generate.")
    parser.add_argument("--all", action="store_true", help="Generate all built-in presets.")
    parser.add_argument("--output", default="output", help="Output directory (default: output).")
    parser.add_argument("--scale", type=float, default=1.0, help="PNG scale factor (default: 1).")
    args = parser.parse_args()
    if args.scale <= 0:
        parser.error("--scale must be greater than zero")
    if not args.all and not args.character:
        parser.error("Choose --character NAME or --all")
    names = sorted(PRESETS) if args.all else [args.character]
    for name in names:
        paths = export_character(name, args.output, args.scale)
        print(f"{name}:")
        for path in paths:
            print(f"  {path}")

if __name__ == "__main__":
    main()
