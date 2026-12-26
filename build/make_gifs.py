"""Generate 4 smooth looping animated GIF demos for README."""

import glob
import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW_DIR = os.path.join(ROOT, "build", "frames_preview")
DOCS_DIR = os.path.join(ROOT, "docs")
os.makedirs(DOCS_DIR, exist_ok=True)


def make_gif(pattern: str, out_name: str, duration_ms=67, size: int = 144, pad: int = 12) -> None:
    files = sorted(glob.glob(os.path.join(PREVIEW_DIR, pattern)))
    if not files:
        raise FileNotFoundError(f"No frames matched {pattern}")
    bg = (18, 22, 56, 255)
    canvas_bg = Image.new("RGBA", (size, size), bg)
    ImageDraw.Draw(canvas_bg).rounded_rectangle((1, 1, size - 2, size - 2), radius=16, fill=bg, outline=(92, 218, 255, 255), width=2)
    inner = size - pad * 2
    frames = []
    for fp in files:
        fr = canvas_bg.copy()
        fr.alpha_composite(Image.open(fp).convert("RGBA").resize((inner, inner), Image.Resampling.LANCZOS), (pad, pad))
        frames.append(fr.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT))
    out_p = os.path.join(DOCS_DIR, out_name)
    frames[0].save(out_p, save_all=True, append_images=frames[1:], duration=duration_ms, loop=0, optimize=True)
    print(f"Saved {out_p} ({len(frames)} frames, {os.path.getsize(out_p)/1024:.1f} KB)")


if __name__ == "__main__":
    make_gif("01_normal_breathe_f*.png", "demo_normal_breathe.gif", duration_ms=[1500, 75, 75, 75, 75, 75, 75, 75])
    make_gif("03_working_f*.png", "demo_working.gif", duration_ms=67)
    make_gif("04_busy_f*.png", "demo_busy.gif", duration_ms=67)
    make_gif("15_link_f*.png", "demo_link.gif", duration_ms=83)
