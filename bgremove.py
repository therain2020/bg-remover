#!/usr/bin/env python3
"""Remove image backgrounds using rembg (ONNX-based)."""

import argparse
import sys
from pathlib import Path

from rembg import remove, new_session
from PIL import Image


def process_image(input_path: Path, output_path: Path, model: str = "u2net") -> None:
    session = new_session(model)
    img = Image.open(input_path)
    result = remove(img, session=session)
    result.save(output_path)
    print(f"  {input_path.name} -> {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Remove image backgrounds, output transparent PNG."
    )
    parser.add_argument("input", help="Input image file or directory")
    parser.add_argument("-o", "--output", help="Output file or directory")
    parser.add_argument(
        "-m", "--model", default="u2net",
        choices=["u2net", "u2net_human_seg", "u2netp", "isnet-general-use",
                 "isnet-anime", "sam"],
        help="Model to use (default: u2net)"
    )
    parser.add_argument(
        "-r", "--recursive", action="store_true",
        help="Process subdirectories recursively"
    )
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    if not input_path.exists():
        print(f"Error: '{args.input}' not found.", file=sys.stderr)
        sys.exit(1)

    if input_path.is_file():
        output_path = Path(args.output).resolve() if args.output else input_path.with_stem(input_path.stem + "_nobg")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        process_image(input_path, output_path, args.model)

    elif input_path.is_dir():
        output_dir = Path(args.output).resolve() if args.output else input_path / "nobg"
        output_dir.mkdir(parents=True, exist_ok=True)

        pattern = "**/*" if args.recursive else "*"
        exts = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tiff"}

        files = [f for f in input_path.glob(pattern) if f.is_file() and f.suffix.lower() in exts]
        if not files:
            print(f"No image files found in '{input_path}'.", file=sys.stderr)
            sys.exit(1)

        print(f"Processing {len(files)} image(s) with model '{args.model}'...")
        for f in files:
            rel = f.relative_to(input_path) if args.recursive else Path(f.name)
            out = output_dir / rel.with_suffix(".png")
            out.parent.mkdir(parents=True, exist_ok=True)
            process_image(f, out, args.model)

        print(f"Done. Output in '{output_dir}'.")


if __name__ == "__main__":
    main()
