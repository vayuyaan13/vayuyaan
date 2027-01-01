#!/usr/bin/env python3
"""Create a JPEG social card from existing, article-specific artwork.

Run locally before committing. Never modifies the source image or article.
SVG sources require Inkscape; raster sources require Pillow only.
"""
import argparse
from pathlib import Path
import subprocess
import tempfile
from PIL import Image, ImageOps

SIZE = (1200, 630)

def create_preview(source: Path, output: Path, description: str) -> None:
    if source.resolve() == output.resolve():
        raise ValueError("Source and output must be different files")
    with tempfile.TemporaryDirectory() as temp:
        raster = source
        if source.suffix.lower() == ".svg":
            raster = Path(temp) / "render.png"
            subprocess.run(["inkscape", str(source.resolve()),
                            "--export-type=png", f"--export-filename={raster}",
                            "--export-width=1200"], check=True, capture_output=True)
        with Image.open(raster) as original:
            original.load()
            art = ImageOps.contain(ImageOps.exif_transpose(original).convert("RGBA"), SIZE,
                                   Image.Resampling.LANCZOS)
            # Preserve all artwork and lettering instead of clipping a 16:9 hero.
            canvas = Image.new("RGB", SIZE, "#f7f8fb")
            canvas.paste(art, ((SIZE[0]-art.width)//2, (SIZE[1]-art.height)//2), art)
        exif = Image.Exif()
        exif[270] = description
        exif[315] = "Vayuyaan"
        output.parent.mkdir(parents=True, exist_ok=True)
        canvas.save(output, "JPEG", quality=88, optimize=True, progressive=True, exif=exif)
        with Image.open(output) as check:
            check.load()
            if check.format != "JPEG" or check.size != SIZE or output.stat().st_size >= 1_000_000:
                raise ValueError(f"Invalid preview: {output}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--description", required=True)
    args = parser.parse_args()
    create_preview(args.source, args.output, args.description)
