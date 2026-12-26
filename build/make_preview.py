"""Generate showcase preview sheets for Seed Doubao Cursors."""

import argparse
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CURSORS = [
    ("01_normal", "常规选择", "Normal Select", False, [], 4, 4),
    ("02_help", "帮助选择", "Help Select", False, [], 4, 4),
    ("03_working", "后台运行", "Working in BG", True, [0, 3, 6, 9], 4, 4),
    ("04_busy", "忙 / 加载中", "Busy / Wait", True, [0, 3, 10, 13], 32, 32),
    ("05_precision", "精确选择", "Precision", False, [], 32, 32),
    ("06_text", "文本选择", "Text Select", False, [], 32, 32),
    ("07_handwriting", "手写", "Handwriting", False, [], 6, 58),
    ("08_unavailable", "不可用", "Unavailable", False, [], 32, 32),
    ("09_size_ns", "垂直调整", "Resize N-S", False, [], 32, 32),
    ("10_size_we", "水平调整", "Resize W-E", False, [], 32, 32),
    ("11_size_nwse", "沿对角线 1", "Resize NW-SE", False, [], 32, 32),
    ("12_size_nesw", "沿对角线 2", "Resize NE-SW", False, [], 32, 32),
    ("13_move", "移动", "Move", False, [], 32, 32),
    ("14_alternate", "候选选择", "Alternate", False, [], 32, 4),
    ("15_link", "链接选择", "Link Select", True, [0, 2, 5, 7], 16, 4),
    ("16_pin", "位置选择", "Location / Pin", False, [], 16, 4),
    ("17_person", "个人选择", "Person Select", False, [], 16, 4),
]


def load_font(size: int, bold: bool = False):
    for p in [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
    ]:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def round_rect(draw, xy, r, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def build_preview(theme: str = "cyan") -> None:
    is_alt = (theme == "violet")
    preview_dir = os.path.join(ROOT, "build", "frames_preview_violet" if is_alt else "frames_preview")
    out_png = os.path.join(ROOT, "docs", "preview_sheet_violet.png" if is_alt else "preview_sheet.png")
    os.makedirs(os.path.dirname(out_png), exist_ok=True)

    W, H = 1520, 1318
    bg_col = (22, 16, 56, 255) if is_alt else (14, 18, 48, 255)
    canvas = Image.new("RGBA", (W, H), bg_col)
    draw = ImageDraw.Draw(canvas)
    hdr_a = (22, 42, 108)
    hdr_b = (86, 56, 178)
    for y in range(118):
        t = y / 118.0
        draw.line([(0, y), (W, y)], fill=(int(hdr_a[0] + t * (hdr_b[0] - hdr_a[0])), int(hdr_a[1] + t * (hdr_b[1] - hdr_a[1])), int(hdr_a[2] + t * (hdr_b[2] - hdr_a[2])), 255))
    draw.rectangle([(0, 116), (W, 120)], fill=(112, 232, 255, 255))

    f_title = load_font(36, bold=True)
    f_sub = load_font(18)
    f_cn = load_font(17, bold=True)
    f_en = load_font(13)
    f_badge = load_font(12, bold=True)
    f_sec = load_font(20, bold=True)

    title = "豆包 Seed 娘 · 星夜紫霓配色 鼠标指针套装（17 全状态）" if is_alt else "豆包 Seed 娘 · 晴空青紫配色 鼠标指针套装（17 全状态）"
    sub = "Neon Violet  |  14 个静态 .cur + 4 个动态 .ani  |  32–128px 4K 超清  |  深浅双主题高对比" if is_alt else "Sky Cyan  |  14 个静态 .cur + 4 个动态 .ani  |  32–128px 4K 超清  |  深浅双主题高对比"
    draw.text((40, 24), title, font=f_title, fill=(252, 250, 255, 255))
    draw.text((40, 74), sub, font=f_sub, fill=(224, 224, 240, 255))

    cols, card_w, card_h, gap_x, gap_y, start_x, start_y = 5, 276, 204, 18, 18, 34, 148
    card_bg = (26, 30, 74, 255)
    card_bd = (96, 152, 238, 255)
    dark_bg = (14, 18, 44, 255)

    for idx, (base, cn, en, is_ani, _, hx, hy) in enumerate(CURSORS):
        row, col = divmod(idx, cols)
        x0 = start_x + col * (card_w + gap_x)
        y0 = start_y + row * (card_h + gap_y)
        round_rect(draw, (x0, y0, x0 + card_w, y0 + card_h), 14, fill=card_bg, outline=card_bd, width=2)
        dark_box = (x0 + 12, y0 + 12, x0 + 134, y0 + 134)
        light_box = (x0 + 142, y0 + 12, x0 + 264, y0 + 134)
        round_rect(draw, dark_box, 10, fill=dark_bg, outline=card_bd, width=1)
        round_rect(draw, light_box, 10, fill=(252, 252, 255, 255), outline=(212, 214, 228, 255), width=1)

        fp = os.path.join(preview_dir, f"{base}_f00.png" if is_ani else f"{base}.png")
        if os.path.exists(fp):
            im = Image.open(fp).convert("RGBA")
            im_big = im.resize((96, 96), Image.Resampling.LANCZOS)
            canvas.alpha_composite(im_big, (dark_box[0] + 13, dark_box[1] + 13))
            canvas.alpha_composite(im_big, (light_box[0] + 13, light_box[1] + 13))
            canvas.alpha_composite(im.resize((26, 26), Image.Resampling.LANCZOS), (light_box[2] - 28, light_box[3] - 28))

        draw.text((x0 + 14, y0 + 146), cn, font=f_cn, fill=(252, 250, 255, 255))
        draw.text((x0 + 14, y0 + 172), f"{en}  ·  ({hx},{hy})", font=f_en, fill=(208, 208, 228, 255))
        badge_col = (46, 148, 246, 255) if is_ani else (94, 72, 198, 255)
        round_rect(draw, (x0 + card_w - 56, y0 + 146, x0 + card_w - 12, y0 + 168), 6, fill=badge_col)
        draw.text((x0 + card_w - 46, y0 + 149), "ANI" if is_ani else "CUR", font=f_badge, fill=(255, 255, 255, 255))

    info_x0 = start_x + 2 * (card_w + gap_x)
    info_y0 = start_y + 3 * (card_h + gap_y)
    info_x1 = start_x + 5 * card_w + 4 * gap_x
    round_rect(draw, (info_x0, info_y0, info_x1, info_y0 + card_h), 14, fill=card_bg, outline=card_bd, width=2)
    draw.text((info_x0 + 26, info_y0 + 22), "Windows 11 全 17 状态完整适配", font=f_sec, fill=(112, 232, 255, 255))
    draw.text((info_x0 + 26, info_y0 + 62), "• 含扩展状态：16_pin.cur（位置选择）/ 17_person.cur（个人选择）", font=f_sub, fill=(244, 244, 255, 255))
    draw.text((info_x0 + 26, info_y0 + 94), "• 4K 多分辨率：静态 32–128px / 动态 32–96px（0.78 标准比例）", font=f_sub, fill=(224, 224, 242, 255))
    pal = "• 配色：星夜深紫 + 电光青环 + 高对比白光晕" if is_alt else "• 配色：晴空青蓝渐变 + 豆包圆环 + 四芒星芒"
    draw.text((info_x0 + 26, info_y0 + 126), pal, font=f_sub, fill=(224, 224, 242, 255))
    draw.text((info_x0 + 26, info_y0 + 158), "• 原设：ZipZipPipe（胖次狐） / 图集：lmy414/ai-chan-sheets · CC BY-NC-SA 4.0", font=load_font(15), fill=(202, 202, 224, 255))

    sec_y = start_y + 4 * (card_h + gap_y) + 18
    draw.text((38, sec_y), "动态指针关键帧预览（ANI Filmstrip）", font=f_sec, fill=(112, 232, 255, 255))
    strip_w, strip_h, strip_y = 468, 166, sec_y + 38
    for i, (base, cn, _, _, f_idxs, _, _) in enumerate([c for c in CURSORS if c[3]]):
        sx0 = start_x + i * (strip_w + 22)
        round_rect(draw, (sx0, strip_y, sx0 + strip_w, strip_y + strip_h), 14, fill=card_bg, outline=card_bd, width=2)
        draw.text((sx0 + 16, strip_y + 12), f"{cn}  ({base}.ani)", font=f_cn, fill=(248, 246, 255, 255))
        for j, fi in enumerate(f_idxs):
            fx0, fy0 = sx0 + 16 + j * 110, strip_y + 46
            round_rect(draw, (fx0, fy0, fx0 + 96, fy0 + 96), 10, fill=dark_bg, outline=card_bd, width=1)
            fp = os.path.join(preview_dir, f"{base}_f{fi:02d}.png")
            if os.path.exists(fp):
                canvas.alpha_composite(Image.open(fp).convert("RGBA").resize((80, 80), Image.Resampling.LANCZOS), (fx0 + 8, fy0 + 12))
            draw.text((fx0 + 8, fy0 + 2), f"F{fi}", font=f_badge, fill=(112, 232, 255, 255))

    draw.text((38, H - 40), "提示：每张卡片左侧为深色主题效果，右侧为浅色主题效果；右下角为实际小尺寸缩略预览。", font=f_sub, fill=(198, 198, 218, 255))
    canvas.convert("RGB").save(out_png, quality=95)
    print(f"Saved preview sheet: {out_png}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", choices=["cyan", "violet"], default="cyan")
    args = ap.parse_args()
    build_preview(args.theme)
