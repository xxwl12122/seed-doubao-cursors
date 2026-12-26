"""Verify all 108 generated .cur and .ani files via native Windows User32 APIs."""

import ctypes
from ctypes import wintypes
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRESET_DIRS = [
    "cursors",
    "cursors_mini",
    "cursors_large",
    "cursors_violet",
    "cursors_violet_mini",
    "cursors_violet_large",
]

EXPECTED = [
    ("01_normal.cur", 2, 2, False),
    ("01_normal_breathe.ani", 2, 2, True),
    ("02_help.cur", 2, 2, False),
    ("03_working.ani", 2, 2, True),
    ("04_busy.ani", 16, 16, True),
    ("05_precision.cur", 16, 16, False),
    ("06_text.cur", 16, 16, False),
    ("07_handwriting.cur", 3, 29, False),
    ("08_unavailable.cur", 16, 16, False),
    ("09_size_ns.cur", 16, 16, False),
    ("10_size_we.cur", 16, 16, False),
    ("11_size_nwse.cur", 16, 16, False),
    ("12_size_nesw.cur", 16, 16, False),
    ("13_move.cur", 16, 16, False),
    ("14_alternate.cur", 16, 2, False),
    ("15_link.ani", 8, 2, True),
    ("16_pin.cur", 8, 2, False),
    ("17_person.cur", 8, 2, False),
]


class ICONINFO(ctypes.Structure):
    _fields_ = [
        ("fIcon", wintypes.BOOL),
        ("xHotspot", wintypes.DWORD),
        ("yHotspot", wintypes.DWORD),
        ("hbmMask", wintypes.HBITMAP),
        ("hbmColor", wintypes.HBITMAP),
    ]


class BITMAP(ctypes.Structure):
    _fields_ = [
        ("bmType", wintypes.LONG),
        ("bmWidth", wintypes.LONG),
        ("bmHeight", wintypes.LONG),
        ("bmWidthBytes", wintypes.LONG),
        ("bmPlanes", wintypes.WORD),
        ("bmBitsPixel", wintypes.WORD),
        ("bmBits", ctypes.c_void_p),
    ]


user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32
user32.LoadCursorFromFileW.argtypes = [wintypes.LPCWSTR]
user32.LoadCursorFromFileW.restype = wintypes.HANDLE
user32.GetIconInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(ICONINFO)]
user32.GetIconInfo.restype = wintypes.BOOL
user32.DestroyCursor.argtypes = [wintypes.HANDLE]
user32.DestroyCursor.restype = wintypes.BOOL
gdi32.DeleteObject.argtypes = [wintypes.HANDLE]
gdi32.DeleteObject.restype = wintypes.BOOL
gdi32.GetObjectW.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p]
gdi32.GetObjectW.restype = ctypes.c_int


def main() -> int:
    ok = True
    total = 0
    for subdir in PRESET_DIRS:
        cdir = os.path.join(ROOT, subdir)
        if not os.path.isdir(cdir):
            print(f"MISSING PRESET DIR: {cdir}")
            ok = False
            continue
        print(f"\n=== Verifying {subdir}/ ===")
        print(f"{'File':<24} {'Size(KB)':>8} {'Loaded':>7} {'W×H':>8} {'Hotspot':>10} {'Expected(32)':>14} {'Status'}")
        print("-" * 88)
        for fname, exp_x, exp_y, _ in EXPECTED:
            total += 1
            path = os.path.join(cdir, fname)
            if not os.path.exists(path):
                print(f"{fname:<24} {'MISSING':>8}")
                ok = False
                continue
            fsize_kb = os.path.getsize(path) / 1024.0
            hcur = user32.LoadCursorFromFileW(path)
            if not hcur:
                print(f"{fname:<24} {fsize_kb:8.1f} {'FAIL':>7}")
                ok = False
                continue
            info = ICONINFO()
            got = user32.GetIconInfo(hcur, ctypes.byref(info))
            w = h = 0
            hx = hy = -1
            if got:
                hx, hy = int(info.xHotspot), int(info.yHotspot)
                bm = BITMAP()
                tb = info.hbmColor if info.hbmColor else info.hbmMask
                if tb and gdi32.GetObjectW(tb, ctypes.sizeof(BITMAP), ctypes.byref(bm)):
                    w, h = int(bm.bmWidth), int(bm.bmHeight)
                if info.hbmColor:
                    gdi32.DeleteObject(info.hbmColor)
                if info.hbmMask:
                    gdi32.DeleteObject(info.hbmMask)
            user32.DestroyCursor(hcur)
            match = (w > 0 and abs(hx - round(exp_x * w / 32.0)) <= 1 and abs(hy - round(exp_y * w / 32.0)) <= 1)
            status = "OK" if (got and match) else "CHECK"
            if status != "OK":
                ok = False
            print(f"{fname:<24} {fsize_kb:8.1f} {'YES':>7} {f'{w}x{h}':>8} {f'({hx},{hy})':>10} {f'({exp_x},{exp_y})':>14} {status}")
    print("-" * 88)
    print(f"CHECKED {total} FILES: " + ("ALL CURSORS PASSED WINDOWS API VERIFICATION!" if ok else "SOME CURSORS FAILED!"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
