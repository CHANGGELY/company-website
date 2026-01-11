#!/usr/bin/env python3
"""
这个脚本是用来把一张包含多个 Logo 方案的 PNG 图，自动裁剪并“矢量化”为 SVG。

你可以把它理解成：把“像素画”（PNG）变成“几何图形”（SVG），这样在网站里缩放不会糊；
并且我们用 `fill=\"currentColor\"` 输出单色 SVG，后面在网页里改 CSS 颜色就行。

为什么要先合成白底？
- 源 PNG 里有大量透明/半透明像素（alpha 通道），不同软件会用不同底色去“合成”（Composite），
  所以你会看到：预览是白底、打开变灰底、发到聊天软件又是白底——本质都是“谁来当底色”的差别。
- 这里统一先把 PNG 合成到纯白底，再做矢量化，就不会出现灰灰的背景干扰轮廓识别。
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import numpy as np
from PIL import Image
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont


@dataclass(frozen=True)
class BBox:
    x0: int
    y0: int
    x1: int
    y1: int


def _darkness_field(img: Image.Image) -> np.ndarray:
    rgb = np.asarray(img.convert("RGB"), dtype=np.float32)
    lum = 0.2126 * rgb[:, :, 0] + 0.7152 * rgb[:, :, 1] + 0.0722 * rgb[:, :, 2]
    return 1.0 - lum / 255.0


def _autocrop(img: Image.Image, *, darkness_threshold: float = 0.06, pad: int = 2) -> Image.Image:
    field = _darkness_field(img)
    mask = field > darkness_threshold
    if not mask.any():
        return img

    ys, xs = np.where(mask)
    x0, y0 = int(xs.min()), int(ys.min())
    x1, y1 = int(xs.max()), int(ys.max())
    x0 = max(0, x0 - pad)
    y0 = max(0, y0 - pad)
    x1 = min(img.width - 1, x1 + pad)
    y1 = min(img.height - 1, y1 + pad)
    return img.crop((x0, y0, x1 + 1, y1 + 1))


def _interp(level: float, v0: float, v1: float) -> float:
    if v0 == v1:
        return 0.5
    return float((level - v0) / (v1 - v0))


def _marching_squares(
    field: np.ndarray,
    *,
    level: float,
) -> list[tuple[tuple[float, float], tuple[float, float]]]:
    h, w = field.shape

    # Corner ordering:
    # v0 ---- v1
    #  |      |
    # v3 ---- v2
    segments: list[tuple[tuple[float, float], tuple[float, float]]] = []

    connect_map: dict[int, list[tuple[str, str]]] = {
        1: [("left", "bottom")],
        2: [("bottom", "right")],
        3: [("left", "right")],
        4: [("top", "right")],
        6: [("top", "bottom")],
        7: [("top", "left")],
        8: [("top", "left")],
        9: [("top", "bottom")],
        11: [("top", "right")],
        12: [("left", "right")],
        13: [("bottom", "right")],
        14: [("left", "bottom")],
    }

    for y in range(h - 1):
        for x in range(w - 1):
            v0 = float(field[y, x])
            v1 = float(field[y, x + 1])
            v2 = float(field[y + 1, x + 1])
            v3 = float(field[y + 1, x])

            i0 = 1 if v0 >= level else 0
            i1 = 1 if v1 >= level else 0
            i2 = 1 if v2 >= level else 0
            i3 = 1 if v3 >= level else 0
            case = (i0 << 3) | (i1 << 2) | (i2 << 1) | i3

            if case == 0 or case == 15:
                continue

            pts: dict[str, tuple[float, float]] = {}
            if i0 != i1:
                t = _interp(level, v0, v1)
                pts["top"] = (x + t, y)
            if i1 != i2:
                t = _interp(level, v1, v2)
                pts["right"] = (x + 1, y + t)
            if i2 != i3:
                t = _interp(level, v2, v3)
                pts["bottom"] = (x + 1 - t, y + 1)
            if i3 != i0:
                t = _interp(level, v3, v0)
                pts["left"] = (x, y + 1 - t)

            # Ambiguous cases: resolve with a simple decider using average.
            if case in (5, 10):
                avg = (v0 + v1 + v2 + v3) / 4.0
                if (avg >= level and case == 5) or (avg < level and case == 10):
                    pairs = [("top", "left"), ("right", "bottom")]
                else:
                    pairs = [("top", "right"), ("bottom", "left")]
                for a, b in pairs:
                    if a in pts and b in pts:
                        segments.append((pts[a], pts[b]))
                continue

            for a, b in connect_map.get(case, []):
                if a in pts and b in pts:
                    segments.append((pts[a], pts[b]))

    return segments


def _qpt(pt: tuple[float, float], decimals: int) -> tuple[float, float]:
    return (round(pt[0], decimals), round(pt[1], decimals))


def _build_loops(
    segments: Iterable[tuple[tuple[float, float], tuple[float, float]]],
    *,
    min_area: float,
    decimals: int = 3,
) -> list[list[tuple[float, float]]]:
    edges: set[tuple[tuple[float, float], tuple[float, float]]] = set()
    neighbors: dict[tuple[float, float], set[tuple[float, float]]] = {}

    for a, b in segments:
        qa = _qpt(a, decimals)
        qb = _qpt(b, decimals)
        if qa == qb:
            continue
        e = (qa, qb) if qa < qb else (qb, qa)
        if e in edges:
            continue
        edges.add(e)
        neighbors.setdefault(qa, set()).add(qb)
        neighbors.setdefault(qb, set()).add(qa)

    def pop_edge(p: tuple[float, float], q: tuple[float, float]) -> None:
        a, b = (p, q) if p < q else (q, p)
        edges.discard((a, b))
        neighbors[p].discard(q)
        neighbors[q].discard(p)
        if not neighbors[p]:
            neighbors.pop(p, None)
        if not neighbors[q]:
            neighbors.pop(q, None)

    loops: list[list[tuple[float, float]]] = []

    while edges:
        start = next(iter(neighbors))
        current = start
        prev: tuple[float, float] | None = None
        loop: list[tuple[float, float]] = [start]

        for _ in range(len(edges) + 10):
            nxts = list(neighbors.get(current, ()))
            if not nxts:
                break
            if prev is None:
                nxt = nxts[0]
            else:
                nxt = nxts[0] if nxts[0] != prev else (nxts[1] if len(nxts) > 1 else nxts[0])
            pop_edge(current, nxt)
            prev, current = current, nxt
            if current == start:
                break
            loop.append(current)

        if len(loop) < 3 or current != start:
            continue

        # Shoelace area (absolute); filter tiny loops.
        area = 0.0
        for (x0, y0), (x1, y1) in zip(loop, loop[1:] + [loop[0]]):
            area += x0 * y1 - x1 * y0
        area = abs(area) / 2.0
        if area >= min_area:
            loops.append(loop)

    return loops


def _loops_to_path(
    loops: list[list[tuple[float, float]]],
    *,
    scale: float,
    offset_x: float = 0.0,
    offset_y: float = 0.0,
) -> str:
    def fmt(v: float, *, offset: float) -> str:
        s = f"{(v - offset) / scale:.4f}".rstrip("0").rstrip(".")
        return s if s else "0"

    parts: list[str] = []
    for loop in loops:
        if not loop:
            continue
        parts.append(f"M {fmt(loop[0][0], offset=offset_x)} {fmt(loop[0][1], offset=offset_y)}")
        for x, y in loop[1:]:
            parts.append(f"L {fmt(x, offset=offset_x)} {fmt(y, offset=offset_y)}")
        parts.append("Z")
    return " ".join(parts)


def vectorize_monochrome_svg(
    img: Image.Image,
    *,
    autocrop: bool = True,
    upscale: int = 6,
    contour_level: float = 0.45,
    min_area_px2: float = 0.5,
    border_px: int = 8,
) -> str:
    if autocrop:
        img = _autocrop(img, darkness_threshold=0.06, pad=2)
    w, h = img.size

    if border_px > 0:
        padded = Image.new("RGB", (w + 2 * border_px, h + 2 * border_px), (255, 255, 255))
        padded.paste(img, (border_px, border_px))
    else:
        padded = img

    resampling = getattr(Image, "Resampling", Image).LANCZOS
    big = padded.resize((padded.width * upscale, padded.height * upscale), resample=resampling)
    field = _darkness_field(big)

    segments = _marching_squares(field, level=contour_level)
    loops = _build_loops(segments, min_area=min_area_px2 * (upscale**2), decimals=3)
    offset = float(border_px * upscale)
    d = _loops_to_path(loops, scale=float(upscale), offset_x=offset, offset_y=offset)

    return (
        f'<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 {w} {h}\">'
        f'<path d=\"{d}\" fill=\"currentColor\" fill-rule=\"evenodd\"/>'
        "</svg>\n"
    )


def _寻找_icon_b_方块镂空(img: Image.Image, *, contour_level: float = 0.45) -> BBox:
    """
    在 icon-b（柱状图 + 折线）里，找到右上角那个“白色正方形缺口”的像素级包围盒。

    说明（用人话）：
    - 我们把图片分成“形状/非形状”两类：黑（柱子）是形状，白（背景/折线空隙）是非形状。
    - 那个正方形缺口在图的右侧，宽高差不多，且会在很多行里重复出现（大约 14 行）。
    - 我们扫描右侧每一行的“白色连续段”，再找出最像“正方形”的那一段。
    """
    field = _darkness_field(img)
    形状_mask = field >= contour_level

    宽, 高 = img.size
    x_起始搜索 = int(宽 * 0.6)

    # 候选段：(x0, x1) -> [y1, y2, ...]
    from collections import defaultdict

    候选段按列: dict[tuple[int, int], list[int]] = defaultdict(list)

    for y in range(高):
        行 = 形状_mask[y]
        x = x_起始搜索
        while x < 宽:
            if not 行[x]:  # 白色/背景
                x0 = x
                while x < 宽 and not 行[x]:
                    x += 1
                x1 = x - 1
                段宽 = x1 - x0 + 1
                # 正方形缺口在右侧，宽度大约 10~20 像素；太宽的通常是外部背景，不要。
                if 10 <= 段宽 <= 20 and x1 > int(宽 * 0.7):
                    候选段按列[(x0, x1)].append(y)
            else:
                x += 1

    if not 候选段按列:
        raise ValueError("icon-b：没有在右侧找到任何“白色连续段”，无法定位方块缺口")

    # 找到“连续高度”最长、且高度接近宽度（更像正方形）的那一段
    最佳: tuple[int, int, int, int, int] | None = None  # (连续高度, x0, x1, y0, y1)

    for (x0, x1), ys in 候选段按列.items():
        ys_sorted = sorted(ys)
        if not ys_sorted:
            continue

        # 计算最长连续区间（y 连续）
        start = prev = ys_sorted[0]
        best_len = 1
        best_seq = (start, prev)
        cur_len = 1

        for y in ys_sorted[1:]:
            if y == prev + 1:
                cur_len += 1
            else:
                if cur_len > best_len:
                    best_len = cur_len
                    best_seq = (start, prev)
                start = y
                cur_len = 1
            prev = y

        if cur_len > best_len:
            best_len = cur_len
            best_seq = (start, prev)

        段高 = best_len
        段宽 = x1 - x0 + 1

        # 过滤掉“长条形”的背景段（比如整条右边空白）
        if not (8 <= 段高 <= 30):
            continue
        if abs(段高 - 段宽) > 10:
            continue

        cand = (段高, x0, x1, best_seq[0], best_seq[1])
        if 最佳 is None or cand[0] > 最佳[0]:
            最佳 = cand

    if 最佳 is None:
        raise ValueError("icon-b：扫描到了候选段，但没有找到像“正方形缺口”的那一个")

    _, x0, x1, y0, y1 = 最佳
    return BBox(x0=x0, y0=y0, x1=x1, y1=y1)


def _寻找_icon_b_折线空隙(img: Image.Image, 方块: BBox, *, contour_level: float = 0.45) -> tuple[int, int]:
    """
    在“方块缺口”下方一行附近，找到折线对应的白色空隙段（返回 x0, x1）。
    这用于估算折线的视觉宽度，方便我们画一个“刚好衔接”的箭头。
    """
    field = _darkness_field(img)
    形状_mask = field >= contour_level

    宽, 高 = img.size
    y_参考 = min(方块.y1 + 1, 高 - 1)
    行 = 形状_mask[y_参考]

    x_起始搜索 = int(宽 * 0.6)
    空隙段: list[tuple[int, int]] = []

    x = x_起始搜索
    while x < 宽:
        if not 行[x]:
            x0 = x
            while x < 宽 and not 行[x]:
                x += 1
            x1 = x - 1
            if x1 >= 方块.x0 - 8 and (x1 - x0 + 1) >= 4 and x1 < 宽 - 1:
                空隙段.append((x0, x1))
        else:
            x += 1

    if not 空隙段:
        raise ValueError("icon-b：找不到折线空隙（无法估算箭头宽度）")

    # 选“最靠近方块”的那一段（一般就是折线空隙）
    return max(空隙段, key=lambda seg: seg[1])


def _生成_icon_b_箭头补丁_path_d(img: Image.Image) -> str:
    """
    生成一个 SVG path 的 d 字符串：
    - 先用一个小矩形把“原来的方块洞”补黑
    - 再在这个矩形里用 even-odd 规则挖出“箭头洞”
    """
    方块 = _寻找_icon_b_方块镂空(img)
    x0_空, x1_空 = _寻找_icon_b_折线空隙(img, 方块)

    方块边长 = int(min(方块.x1 - 方块.x0 + 1, 方块.y1 - 方块.y0 + 1))
    折线宽 = int(x1_空 - x0_空 + 1)

    # 为了盖住原方块洞边缘可能残留的 1px 白边，矩形稍微“外扩”一点点
    rect_x0 = 方块.x0 - 1
    rect_y0 = 方块.y0 - 1
    rect_x1 = 方块.x1 + 2
    rect_y1 = 方块.y1 + 1

    # 箭头（白洞）顶点坐标：按当前这张图的比例，做一个“像原图那样”的箭头头部
    tail_x0 = rect_x0
    tail_y = rect_y1
    tail_x1 = tail_x0 + max(6, 折线宽 - 1)  # 让尾巴宽度接近折线宽

    p0 = (tail_x0, tail_y)
    p1 = (tail_x1, tail_y)
    p2 = (tail_x1 + 3, tail_y - 2)
    p3 = (方块.x1, 方块.y0 + 1)
    p4 = (tail_x0 + max(4, 折线宽 - 3), 方块.y0 + max(3, 方块边长 // 2 - 1))
    p5 = (tail_x0, 方块.y0 + max(6, 方块边长 - 5))

    # 强制把点夹在矩形内，避免 even-odd 造成“矩形外也被挖/被填”
    def clamp(v: int, lo: int, hi: int) -> int:
        return max(lo, min(hi, v))

    def cp(pt: tuple[int, int]) -> tuple[int, int]:
        x, y = pt
        return (
            clamp(x, rect_x0, rect_x1),
            clamp(y, rect_y0, rect_y1),
        )

    p0, p1, p2, p3, p4, p5 = map(cp, (p0, p1, p2, p3, p4, p5))

    print(
        "[icon-b] 箭头补丁参数：",
        f"方块=({方块.x0},{方块.y0})-({方块.x1},{方块.y1})",
        f"折线宽≈{折线宽}px",
        f"补丁矩形=({rect_x0},{rect_y0})-({rect_x1},{rect_y1})",
    )

    rect = f"M {rect_x0} {rect_y0} H {rect_x1} V {rect_y1} H {rect_x0} Z"
    arrow = f"M {p0[0]} {p0[1]} L {p1[0]} {p1[1]} L {p2[0]} {p2[1]} L {p3[0]} {p3[1]} L {p4[0]} {p4[1]} L {p5[0]} {p5[1]} Z"
    return f"{rect} {arrow}"


def _svg_追加_path(svg: str, *, path_d: str) -> str:
    patch = f'<path d="{path_d}" fill="currentColor" fill-rule="evenodd"/>'
    if "</svg>" not in svg:
        raise ValueError("SVG 内容不包含 </svg>，无法追加补丁")
    return svg.replace("</svg>", patch + "</svg>", 1)


def _font_text_to_svg_path(font: TTFont, text: str, *, x_offset: float = 0.0) -> tuple[str, float]:
    cmap = font.getBestCmap()
    if not cmap:
        raise ValueError("Font has no cmap table")
    glyph_set = font.getGlyphSet()
    hmtx = font["hmtx"].metrics

    x = float(x_offset)
    chunks: list[str] = []

    for ch in text:
        glyph_name = cmap.get(ord(ch))
        if glyph_name is None:
            continue
        glyph = glyph_set[glyph_name]
        pen = SVGPathPen(glyph_set)
        tpen = TransformPen(pen, (1, 0, 0, 1, x, 0))
        glyph.draw(tpen)
        cmd = pen.getCommands()
        if cmd:
            chunks.append(cmd)
        x += float(hmtx.get(glyph_name, (0, 0))[0])

    return " ".join(chunks), x


def generate_wordmark_svg(
    *,
    font_regular_path: Path,
    font_italic_path: Path,
    text_italic: str = "HZ",
    text_regular: str = "Crypquan",
    gap_em: float = -0.02,
    font_size: float = 1000.0,
) -> str:
    regular = TTFont(str(font_regular_path))
    italic = TTFont(str(font_italic_path))

    units_per_em = float(regular["head"].unitsPerEm)
    scale = font_size / units_per_em

    d1, x1 = _font_text_to_svg_path(italic, text_italic, x_offset=0.0)
    gap = gap_em * units_per_em
    d2, x2 = _font_text_to_svg_path(regular, text_regular, x_offset=x1 + gap)
    d = f"{d1} {d2}".strip()

    ascent = float(regular["hhea"].ascent)
    descent = float(regular["hhea"].descent)  # usually negative
    height_units = ascent - descent
    width_units = max(x2, x1)

    w = width_units * scale
    h = height_units * scale

    # Flip Y axis and place baseline so the glyphs are fully visible.
    transform = f"translate(0 {ascent * scale:.4f}) scale({scale:.4f} {-scale:.4f})"

    return (
        f'<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 {w:.4f} {h:.4f}\">'
        f'<g transform=\"{transform}\"><path d=\"{d}\" fill=\"currentColor\"/></g>'
        "</svg>\n"
    )


def main() -> None:
    src = Path("ChatGPT Image 2026年1月11日 14_59_43.png")
    if not src.exists():
        raise SystemExit(f"Missing source image: {src}")

    out_dir = Path("public/logo")
    out_dir.mkdir(parents=True, exist_ok=True)

    # Composite onto white to avoid the weird semi-transparent gray background in the source PNG.
    rgba = Image.open(src).convert("RGBA")
    white = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
    full = Image.alpha_composite(white, rgba).convert("RGB")

    rois: dict[str, BBox] = {
        # B icon (top-right): bar chart + trend line
        "icon-b": BBox(980, 120, 1280, 320),
        # C icon (bottom): rounded-square chart icon on the right of the wordmark
        "icon-c": BBox(1020, 690, 1205, 830),
    }

    for name, roi in rois.items():
        crop = full.crop((roi.x0, roi.y0, roi.x1 + 1, roi.y1 + 1))
        if name == "icon-b":
            crop = _autocrop(crop, darkness_threshold=0.06, pad=2)
            svg = vectorize_monochrome_svg(crop, autocrop=False)
            svg = _svg_追加_path(svg, path_d=_生成_icon_b_箭头补丁_path_d(crop))
        else:
            svg = vectorize_monochrome_svg(crop)
        (out_dir / f"{name}.svg").write_text(svg, encoding="utf-8")

    font_dir = Path("public/fonts/poppins")
    bold = font_dir / "Poppins-Bold.ttf"
    bold_italic = font_dir / "Poppins-BoldItalic.ttf"
    if bold.exists() and bold_italic.exists():
        svg = generate_wordmark_svg(font_regular_path=bold, font_italic_path=bold_italic)
    else:
        wordmark_roi = BBox(350, 650, 1030, 900)
        crop = full.crop((wordmark_roi.x0, wordmark_roi.y0, wordmark_roi.x1 + 1, wordmark_roi.y1 + 1))
        svg = vectorize_monochrome_svg(crop)
    (out_dir / "wordmark.svg").write_text(svg, encoding="utf-8")

    print("Wrote:")
    for name in ("icon-b", "icon-c", "wordmark"):
        print("-", out_dir / f"{name}.svg")


if __name__ == "__main__":
    main()
