#!/usr/bin/env python3
import argparse
import os

from PIL import Image, ImageDraw, ImageFont


def load_font(size):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def main():
    parser = argparse.ArgumentParser(description="Render log text to PNG.")
    parser.add_argument("--log", required=True, help="Log file path.")
    parser.add_argument("--output", required=True, help="Output PNG path.")
    parser.add_argument("--font-size", type=int, default=16)
    parser.add_argument("--padding", type=int, default=24)
    args = parser.parse_args()

    with open(args.log, "r", encoding="utf-8") as handle:
        lines = [line.rstrip("\n") for line in handle]

    font = load_font(args.font_size)
    dummy_img = Image.new("RGB", (1, 1))
    drawer = ImageDraw.Draw(dummy_img)
    line_height = drawer.textbbox((0, 0), "Ag", font=font)[3] + 6
    max_width = 0
    for line in lines:
        width = drawer.textbbox((0, 0), line or " ", font=font)[2]
        max_width = max(max_width, width)

    width = max_width + args.padding * 2
    height = line_height * len(lines) + args.padding * 2
    image = Image.new("RGB", (width, height), color=(18, 18, 18))
    draw = ImageDraw.Draw(image)

    y = args.padding
    for line in lines:
        draw.text((args.padding, y), line, font=font, fill=(230, 230, 230))
        y += line_height

    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    image.save(args.output)


if __name__ == "__main__":
    main()
