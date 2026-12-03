#!/usr/bin/env python3
"""Check one opaque SDR sRGB pair; exit 0 pass, 1 fail, 2 unsupported input.

This does not infer typography, composite alpha, resolve dynamic colors, map
gamuts, or establish whole-interface accessibility compliance.
"""
import argparse
import json
import math
import re


def luminance(value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValueError("expected opaque sRGB #RRGGBB; resolve/convert other formats first")
    channels = [int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return sum(v * weight for v, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def check(foreground, background, minimum=4.5):
    if isinstance(minimum, bool) or not isinstance(minimum, (int, float)) or not math.isfinite(minimum) or not 1 <= minimum <= 21:
        raise ValueError("minimum must be a finite number from 1 through 21")
    a, b = luminance(foreground), luminance(background)
    ratio = (max(a, b) + 0.05) / (min(a, b) + 0.05)
    return {
        "status": "PASS" if ratio >= minimum else "FAIL",
        "foreground": foreground,
        "background": background,
        "color_space": "sRGB",
        "ratio": ratio,
        "minimum": minimum,
        "limits": "One opaque SDR pair only; typography, compositing, gamut and interface compliance not evaluated.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("foreground")
    parser.add_argument("background")
    parser.add_argument("--minimum", type=float, default=4.5)
    args = parser.parse_args()
    try:
        result = check(args.foreground, args.background, args.minimum)
    except ValueError as error:
        print(json.dumps({"status": "UNSUPPORTED_OR_INVALID", "error": str(error)}))
        return 2
    print(json.dumps(result, indent=2))
    return int(result["status"] != "PASS")


if __name__ == "__main__":
    raise SystemExit(main())
