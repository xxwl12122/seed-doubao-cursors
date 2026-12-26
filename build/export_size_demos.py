"""Extract 48x48 transparent PNGs directly from built .cur/.ani presets for 3-size comparison."""

import os
import struct
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_dib_from_cur_bytes(data: bytes, target_size: int = 48) -> Image.Image:
    _, _, count = struct.unpack_from("<HHH", data, 0)
    for i in range(count):
        wb, hb, _, _, _, _, size_in_bytes, offset = struct.unpack_from("<BBBBHHII", data, 6 + i * 16)
        w = 256 if wb == 0 else wb
        h = 256 if hb == 0 else hb
        if w == target_size and h == target_size:
            xor = data[offset + 40:offset + 40 + w * h * 4]
            arr = np.frombuffer(xor, dtype=np.uint8).reshape((h, w, 4))
            return Image.fromarray(arr[::-1, :, [2, 1, 0, 3]].copy(), mode="RGBA")
    raise ValueError(f"Size {target_size} not found")


def read_first_cur_from_ani(ani_path: str) -> bytes:
    with open(ani_path, "rb") as f:
        data = f.read()
    idx = data.find(b"icon")
    length = struct.unpack_from("<I", data, idx + 4)[0]
    return data[idx + 8:idx + 8 + length]


def export_theme(out_web_subdir: str, preset_map: dict) -> None:
    out_dir = os.path.join(ROOT, "docs", out_web_subdir, "sizes")
    os.makedirs(out_dir, exist_ok=True)
    for label, folder in preset_map.items():
        for stem, fname, is_ani in [("01_normal", "01_normal.cur", False), ("04_busy", "04_busy.ani", True), ("15_link", "15_link.ani", True)]:
            p = os.path.join(ROOT, folder, fname)
            cur_bytes = read_first_cur_from_ani(p) if is_ani else open(p, "rb").read()
            read_dib_from_cur_bytes(cur_bytes, 48).save(os.path.join(out_dir, f"{stem}_{label}.png"))
    print(f"Exported sizes for {out_web_subdir}")


if __name__ == "__main__":
    export_theme("web_cursors", {"mini": "cursors_mini", "standard": "cursors", "large": "cursors_large"})
    export_theme("web_cursors_violet", {"mini": "cursors_violet_mini", "standard": "cursors_violet", "large": "cursors_violet_large"})
