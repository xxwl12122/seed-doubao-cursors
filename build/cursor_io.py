"""Spec-compliant Windows .cur and .ani binary encoder (uncompressed 32-bit BGRA DIB)."""

import struct
from typing import Dict, List, Optional, Tuple
import numpy as np
from PIL import Image


def _encode_dib_bgra(img: Image.Image) -> bytes:
    """Encode an RGBA PIL Image as a bottom-up 32-bit uncompressed BGRA DIB + 1bpp AND mask."""
    rgba = np.array(img.convert("RGBA"), dtype=np.uint8)
    h, w, _ = rgba.shape

    header = struct.pack(
        "<IIIHHIIIIII",
        40,
        w,
        h * 2,
        1,
        32,
        0,
        w * h * 4,
        0,
        0,
        0,
        0,
    )

    xor_arr = rgba[::-1, :, [2, 1, 0, 3]].copy()
    xor_arr[xor_arr[:, :, 3] == 0, :3] = 0
    xor_bytes = xor_arr.tobytes()

    alpha_bu = rgba[::-1, :, 3]
    row_bytes = ((w + 31) // 32) * 4
    and_buf = bytearray(row_bytes * h)
    for y in range(h):
        row = alpha_bu[y]
        row_off = y * row_bytes
        for x in range(w):
            if row[x] < 128:
                and_buf[row_off + (x >> 3)] |= 0x80 >> (x & 7)

    return header + xor_bytes + bytes(and_buf)


def encode_cur_bytes(
    frames_by_size: Dict[int, Image.Image],
    hotspots_by_size: Dict[int, Tuple[int, int]],
) -> bytes:
    """Build an in-memory Windows .cur file from size->RGBA Image and size->(hx, hy) maps."""
    sizes = sorted(frames_by_size.keys())
    count = len(sizes)
    header = struct.pack("<HHH", 0, 2, count)

    entries = []
    payloads = []
    offset = 6 + 16 * count

    for sz in sizes:
        img = frames_by_size[sz]
        if img.size != (sz, sz):
            img = img.resize((sz, sz), Image.Resampling.LANCZOS)
        dib = _encode_dib_bgra(img)
        hx, hy = hotspots_by_size[sz]
        hx = max(0, min(sz - 1, int(hx)))
        hy = max(0, min(sz - 1, int(hy)))
        w_byte = 0 if sz >= 256 else sz
        h_byte = 0 if sz >= 256 else sz
        entry = struct.pack(
            "<BBBBHHII",
            w_byte,
            h_byte,
            0,
            0,
            hx,
            hy,
            len(dib),
            offset,
        )
        entries.append(entry)
        payloads.append(dib)
        offset += len(dib)

    return header + b"".join(entries) + b"".join(payloads)


def write_cur(
    path: str,
    frames_by_size: Dict[int, Image.Image],
    hotspots_by_size: Dict[int, Tuple[int, int]],
) -> bytes:
    data = encode_cur_bytes(frames_by_size, hotspots_by_size)
    with open(path, "wb") as f:
        f.write(data)
    return data


def _riff_chunk(fourcc: bytes, data: bytes) -> bytes:
    pad = b"\x00" if (len(data) & 1) else b""
    return fourcc + struct.pack("<I", len(data)) + data + pad


def _riff_list(list_type: bytes, chunks: List[bytes]) -> bytes:
    return _riff_chunk(b"LIST", list_type + b"".join(chunks))


def write_ani(
    path: str,
    cur_frames_bytes: List[bytes],
    jiffies: int = 4,
    rates: Optional[List[int]] = None,
    title: str = "Seed Doubao Cursor",
    author: str = "Seed Doubao Cursors",
) -> None:
    """Write a spec-compliant Windows RIFF ACON .ani animated cursor file."""
    n = len(cur_frames_bytes)
    assert n >= 1, "ANI requires at least one frame"
    if rates is not None:
        assert len(rates) == n, f"rates length ({len(rates)}) must match frames ({n})"

    inam = _riff_chunk(b"INAM", title.encode("ascii", errors="replace") + b"\x00")
    iart = _riff_chunk(b"IART", author.encode("ascii", errors="replace") + b"\x00")
    info_list = _riff_list(b"INFO", [inam, iart])

    anih_data = struct.pack("<9I", 36, n, n, 0, 0, 0, 1, jiffies, 1)
    anih = _riff_chunk(b"anih", anih_data)
    rate_chunk = _riff_chunk(b"rate", struct.pack(f"<{n}I", *rates)) if rates else b""
    icon_chunks = [_riff_chunk(b"icon", frame) for frame in cur_frames_bytes]
    fram_list = _riff_list(b"fram", icon_chunks)

    riff = _riff_chunk(b"RIFF", b"ACON" + info_list + anih + rate_chunk + fram_list)
    with open(path, "wb") as f:
        f.write(riff)
