#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["opencv-python-headless>=4.8,<5", "numpy>=1.24"]
# ///
"""Inspect an image region, or cover marks with nearby texture.

  unmark.py view  IMAGE OUT.png X1,Y1,X2,Y2 [--zoom 2]
  unmark.py clean IMAGE OUT.png --circle CX,CY,R:DX,DY --rect X1,Y1,X2,Y2:DX,DY ...

All coordinates are pixels of the real file, not of a downscaled preview.
DX,DY is where the replacement texture comes from, relative to the mark:
"10,115" copies from 10 px right and 115 px below.
"""
import argparse
import sys

import cv2
import numpy as np


def ints(text, count, what):
    try:
        values = [int(v) for v in text.split(",")]
    except ValueError:
        values = []
    if len(values) != count:
        sys.exit(f"{what}: expected {count} comma-separated integers, got '{text}'")
    return values


def load(path):
    image = cv2.imread(path, cv2.IMREAD_COLOR)
    if image is None:
        sys.exit(f"cannot read image: {path}")
    return image


def save(path, image):
    if not cv2.imwrite(path, image):
        sys.exit(f"cannot write image: {path}")


def view(args):
    image = load(args.image)
    h, w = image.shape[:2]
    x1, y1, x2, y2 = ints(args.box, 4, "box")
    x1, y1, x2, y2 = max(0, x1), max(0, y1), min(w, x2), min(h, y2)
    if x2 <= x1 or y2 <= y1:
        sys.exit(f"box is empty inside a {w}x{h} image")
    crop = image[y1:y2, x1:x2]
    crop = cv2.resize(crop, None, fx=args.zoom, fy=args.zoom, interpolation=cv2.INTER_CUBIC)
    save(args.out, crop)
    print(f"image {w}x{h}; wrote {args.out} = box ({x1},{y1})-({x2},{y2}) at {args.zoom}x")


def cover(image, mask, dx, dy):
    h, w = image.shape[:2]
    ys, xs = np.where(mask > 0)
    if xs.size == 0:
        sys.exit("a mark lies fully outside the image")
    # seamlessClone fails when the mask touches the image border.
    mask[0, :] = mask[-1, :] = 0
    mask[:, 0] = mask[:, -1] = 0
    ys, xs = np.where(mask > 0)
    shift = np.float32([[1, 0, -dx], [0, 1, -dy]])
    source = cv2.warpAffine(image, shift, (w, h), borderMode=cv2.BORDER_REFLECT)
    center = (int(xs.min() + xs.max()) // 2, int(ys.min() + ys.max()) // 2)
    return cv2.seamlessClone(source, image, mask, center, cv2.NORMAL_CLONE)


def clean(args):
    image = load(args.image)
    h, w = image.shape[:2]
    if not args.circle and not args.rect:
        sys.exit("give at least one --circle or --rect")
    for spec in args.circle:
        shape, _, offset = spec.partition(":")
        cx, cy, r = ints(shape, 3, "--circle")
        dx, dy = ints(offset, 2, "--circle offset")
        mask = np.zeros((h, w), np.uint8)
        cv2.circle(mask, (cx, cy), r, 255, -1)
        image = cover(image, mask, dx, dy)
    for spec in args.rect:
        shape, _, offset = spec.partition(":")
        x1, y1, x2, y2 = ints(shape, 4, "--rect")
        dx, dy = ints(offset, 2, "--rect offset")
        mask = np.zeros((h, w), np.uint8)
        cv2.rectangle(mask, (x1, y1), (x2, y2), 255, -1)
        image = cover(image, mask, dx, dy)
    save(args.out, image)
    print(f"wrote {args.out} ({w}x{h})")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("view")
    p.add_argument("image")
    p.add_argument("out")
    p.add_argument("box")
    p.add_argument("--zoom", type=float, default=2.0)
    p.set_defaults(run=view)
    p = sub.add_parser("clean")
    p.add_argument("image")
    p.add_argument("out")
    p.add_argument("--circle", action="append", default=[])
    p.add_argument("--rect", action="append", default=[])
    p.set_defaults(run=clean)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
