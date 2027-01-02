---
name: unmark
description: "Take a small unwanted mark out of a photo or image file and save a clean full-resolution copy: a watermark, corner logo, badge, signature, credit or caption line, date stamp, stray text or small object. Use whenever the user names or shares an image (jpg, png, webp, heic) and wants something on it removed, erased, cleaned off, taken out or gone, or wants a clean copy for a wallpaper or print, even if they never say 'watermark' and only say 'remove that text' or 'the thing in the corner'. Load it before you open the image or write your own inpainting code, and before deciding whether a credit line may be removed: the skill has the method and that rule. Not for adding watermarks, background removal, resizing, cropping, compression, or marks in PDFs, CSS or code."
compatibility: "Needs Python 3.9+ and either uv or pip, with network access on the first run to fetch opencv-python-headless and numpy. The size check uses sips on macOS."
---

# unmark

Covers small marks on an image (watermark, corner logo, copyright line, date stamp, a stray object) with texture copied from right beside them, so the result keeps the image's grain and resolution. The work is done by `scripts/unmark.py`; your job is to find the marks, pick where the replacement texture comes from, and look at the result.

## When this applies

- The mark is small against its surroundings and sits on texture that repeats nearby: sky, cloud, sand, wall, water, grass, blur.
- Not a fit: a mark across a face, across fine structure (text, architecture, hands), or tiled over the whole image. Nearby texture cannot rebuild those. Say so, and offer a crop instead, or a generative fill tool if the user has one.

The clean copy is for the user's own use (wallpaper, their own image, a print for themselves). If they say they will repost, sell or pass off someone else's work with the credit removed, don't do it; explain that the mark is the creator's attribution.

## Workflow

1. **Find the real file and its size.** The image you see in chat is usually downscaled; the script works in real pixels. `sips -g pixelWidth -g pixelHeight "<file>"` on macOS; anywhere else, the `view` command in step 3 prints the real size. Scale = real width ÷ shown width; multiply your estimated positions by it.

2. **Pick how to run the script.** It declares its own dependencies (OpenCV and NumPy), so `uv run <skill-dir>/scripts/unmark.py ...` needs no setup; `uv` caches them after the first run. The commands below are written that way.

   Without `uv`, build a virtual environment once, outside any project so later runs are instant, and use `~/.cache/eos-unmark/venv/bin/python` in place of `uv run`:

   ```bash
   V=~/.cache/eos-unmark/venv
   [ -x $V/bin/python ] || { python3 -m venv $V && $V/bin/pip install -q "opencv-python-headless>=4.8,<5" "numpy>=1.24"; }
   ```

3. **Look at each mark up close.** Look over the whole image first: there is often a second mark (a corner logo as well as a caption). Then crop a generous box around each one and Read the crop:

   ```bash
   uv run <skill-dir>/scripts/unmark.py view "<file>" <scratchpad>/mark1.png 0,0,300,300 --zoom 2
   ```

   From the crop, work out the mark's exact shape in real pixels: crop position ÷ zoom + box origin. Pad it by 5–10 px, because soft edges and drop shadows reach further than they look.

4. **Choose the source texture.** For each mark pick an offset `DX,DY` to a nearby area of the same texture and brightness that is clean of the mark and of any strong edge. Flat areas (sand, sky): go sideways, 1–1.5 mark widths. Clouds, foliage: go to whichever side looks most alike. The source must stay inside the image.

5. **Clean, into a new file.** Never overwrite the original: a bad patch must be undoable. Use a circle for round logos and a rectangle for text lines; repeat the flags for several marks:

   ```bash
   uv run <skill-dir>/scripts/unmark.py clean "<file>" <scratchpad>/out.png \
     --circle 61,77,57:10,115 --rect 1435,1450,1665,1510:-280,0
   ```

6. **Check, then deliver.** Run `view` on `out.png` with the same boxes and Read each crop. If you can see a leftover edge of the mark, grow the shape. If you can see a repeated feature, a smear or a brightness step, try another offset. Only then copy the result next to the original with a clear name (`<name>-clean.png`), and tell the user the path, that the original is untouched, and anything that is not perfect.

## Why these choices

- **Blended cloning over plain inpainting.** OpenCV's `inpaint` smears anything wider than a few pixels into a blur that shows on a large screen. `seamlessClone` pastes real texture and matches its colour to the surroundings at the border.
- **PNG output.** Saving again as JPEG would recompress the whole image for no gain.
- **Verify by zooming.** A patch that is invisible at chat size can be obvious at full size on a monitor, which is where a wallpaper is seen.
