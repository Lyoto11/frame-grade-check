"""Measure simple color-cast signals in an image frame.

The tool reports average RGB, green-minus-red and blue-minus-red deltas,
and a plain-language verdict. It is meant for quick checks when comparing
a graded frame against a reference frame, especially unwanted green/gray casts.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def verdict(green_minus_red: float, blue_minus_red: float) -> str:
    if green_minus_red > 6:
        return "green cast likely"
    if blue_minus_red > 10:
        return "blue/cold cast likely"
    if green_minus_red < -12:
        return "warm cast likely"
    return "no strong cast detected"


def analyze_pixels(pixels: list[tuple[int, int, int]]) -> dict:
    if not pixels:
        raise ValueError("no pixels to analyze")
    count = len(pixels)
    avg = [sum(p[i] for p in pixels) / count for i in range(3)]
    gmr = avg[1] - avg[0]
    bmr = avg[2] - avg[0]
    return {
        "pixels": count,
        "average_rgb": [round(v, 2) for v in avg],
        "green_minus_red": round(gmr, 2),
        "blue_minus_red": round(bmr, 2),
        "verdict": verdict(gmr, bmr),
    }


def load_pixels(path: Path) -> list[tuple[int, int, int]]:
    try:
        from PIL import Image
    except ImportError as exc:
        raise SystemExit("Install Pillow first: pip install pillow") from exc
    with Image.open(path) as image:
        rgb = image.convert("RGB")
        rgb.thumbnail((320, 320))
        return list(rgb.getdata())


def main() -> None:
    parser = argparse.ArgumentParser(description="Check an image frame for color cast")
    parser.add_argument("image", type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze_pixels(load_pixels(args.image)), indent=2))


if __name__ == "__main__":
    main()
