#!/usr/bin/env python3
"""
生成“从最简 LC 谐振电路到完整 20MHz 50Ω 晶体振荡器”的 9 集连环画式分步原理图 SVG：
输出目录：docs/images/evolution/step01_*.svg ~ step09_*.svg

视觉设计原则：
- 上一步已讲过的电路：使用沉稳的蓝灰/深绿色线条
- 本步新增加的电路：使用醒目的浅橙/浅黄高亮底框 + 橙红色元器件轮廓与标注，一眼看出“这一步加了啥”
- 每张图顶部带集数标题栏，底部带“本步解决了什么 / 下一步面临什么新麻烦”连环画衔接条
"""

import math
import os
from xml.sax.saxutils import escape

OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs", "images", "evolution"))
os.makedirs(OUT_DIR, exist_ok=True)

FONT = "PingFang SC, Hiragino Sans GB, WenQuanYi Micro Hei, Noto Sans CJK SC, Arial, sans-serif"

# Color themes: "old" (existing circuit), "new" (newly added in this step), "pwr" (power rail)
PALETTE = {
    "old": {
        "wire": "#475569",
        "comp": "#334155",
        "comp_fill": "#F8FAFC",
        "ref": "#1E293B",
        "val": "#64748B",
        "xtal": "#6D28D9",
        "xtal_fill": "#F5F3FF",
        "bjt": "#92400E",
        "bjt_fill": "#FEFCE8",
        "pwr": "#991B1B",
        "net": "#0F766E",
    },
    "new": {
        "wire": "#DC2626",
        "comp": "#C2410C",
        "comp_fill": "#FFF7ED",
        "ref": "#9A3412",
        "val": "#B45309",
        "xtal": "#7C3AED",
        "xtal_fill": "#EDE9FE",
        "bjt": "#DC2626",
        "bjt_fill": "#FEF2F2",
        "pwr": "#DC2626",
        "net": "#B91C1C",
    },
}


class ComicSVG:
    def __init__(self, width, height, step_num, total_steps, title, subtitle):
        self.w = width
        self.h = height
        self.els = []
        self._draw_frame(step_num, total_steps, title, subtitle)

    def add(self, s):
        self.els.append(s)

    def _draw_frame(self, step_num, total_steps, title, subtitle):
        # Outer card border
        self.add(f'<rect x="10" y="10" width="{self.w-20}" height="{self.h-20}" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>')
        # Header banner
        self.add(f'<rect x="10" y="10" width="{self.w-20}" height="74" rx="12" fill="#0F172A"/>')
        self.add(f'<rect x="10" y="64" width="{self.w-20}" height="20" fill="#0F172A"/>')
        # Step badge
        badge_w = 132
        self.add(f'<rect x="28" y="26" width="{badge_w}" height="32" rx="16" fill="#F97316"/>')
        self.text(28 + badge_w / 2, 47, f"第 {step_num} 集 / 共 {total_steps} 集", size=14, color="#FFFFFF", anchor="middle", weight="bold")
        # Title & subtitle
        self.text(176, 44, title, size=20, color="#FFFFFF", weight="bold")
        self.text(176, 68, subtitle, size=12.5, color="#CBD5E1")

    def legend_bar(self, x, y, show_old=True):
        """Draw small legend showing Existing vs Newly Added."""
        cx = x
        if show_old:
            self.add(f'<rect x="{cx}" y="{y}" width="16" height="10" rx="2" fill="#F8FAFC" stroke="#475569" stroke-width="1.8"/>')
            self.text(cx + 22, y + 9, "上一步已有电路", size=11.5, color="#475569", weight="bold")
            cx += 130
        self.add(f'<rect x="{cx}" y="{y}" width="16" height="10" rx="2" fill="#FFF7ED" stroke="#DC2626" stroke-width="2"/>')
        self.text(cx + 22, y + 9, "本步新增电路", size=11.5, color="#DC2626", weight="bold")

    def footer_bar(self, solved_text, next_text, next_is_final=False):
        y = self.h - 84
        half = (self.w - 60) / 2
        # Left box: Solved
        self.add(f'<rect x="24" y="{y}" width="{half}" height="58" rx="8" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>')
        self.text(38, y + 21, "本步搞定了什么", size=12.5, color="#065F46", weight="bold")
        self.text(38, y + 43, solved_text, size=12, color="#064E3B")
        # Right box: Next problem
        rx = 36 + half
        if next_is_final:
            self.add(f'<rect x="{rx}" y="{y}" width="{half}" height="58" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>')
            self.text(rx + 14, y + 21, "下一步：合体验收！", size=12.5, color="#1D4ED8", weight="bold")
            self.text(rx + 14, y + 43, next_text, size=12, color="#1E3A8A")
        else:
            self.add(f'<rect x="{rx}" y="{y}" width="{half}" height="58" rx="8" fill="#FEF2F2" stroke="#F87171" stroke-width="1.5"/>')
            self.text(rx + 14, y + 21, "但还有个新麻烦（下一集解决）", size=12.5, color="#991B1B", weight="bold")
            self.text(rx + 14, y + 43, next_text, size=12, color="#7F1D1D")

    def text(self, x, y, txt, size=12, color="#111827", anchor="start", weight="normal"):
        self.add(
            f'<text x="{x}" y="{y}" font-family="{FONT}" '
            f'font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(str(txt))}</text>'
        )

    def multiline_text(self, x, y, lines, size=11.5, color="#334155", lh=18, weight="normal", anchor="start"):
        for i, line in enumerate(lines):
            self.text(x, y + i * lh, line, size=size, color=color, weight=weight, anchor=anchor)

    def highlight_box(self, x, y, w, h, title, mode="new"):
        if mode == "new":
            fill, stroke, badge_bg, badge_fg = "#FFF7ED", "#F97316", "#EA580C", "#FFFFFF"
        elif mode == "info":
            fill, stroke, badge_bg, badge_fg = "#F0F9FF", "#38BDF8", "#0284C7", "#FFFFFF"
        else:
            fill, stroke, badge_bg, badge_fg = "#F8FAFC", "#94A3B8", "#64748B", "#FFFFFF"
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.8" stroke-dasharray="7,4"/>')
        bw = max(len(title) * 12 + 22, 100)
        self.add(f'<rect x="{x+12}" y="{y-12}" width="{bw}" height="24" rx="12" fill="{badge_bg}"/>')
        self.text(x + 12 + bw / 2, y + 4, title, size=11.8, color=badge_fg, anchor="middle", weight="bold")

    def callout(self, x, y, w, h, title, lines, bg="#FEFCE8", stroke="#EAB308", title_color="#854D0E"):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{bg}" stroke="{stroke}" stroke-width="1.5"/>')
        self.text(x + 12, y + 20, title, size=12, color=title_color, weight="bold")
        self.multiline_text(x + 12, y + 38, lines, size=11.2, color="#334155", lh=17)

    def pill(self, x, y, txt, bg="#DBEAFE", fg="#1E40AF", size=11):
        pw = len(txt) * 8.5 + 16
        self.add(f'<rect x="{x - pw/2}" y="{y - 13}" width="{pw}" height="20" rx="10" fill="{bg}"/>')
        self.text(x, y + 1, txt, size=size, color=fg, anchor="middle", weight="bold")

    def wire(self, x1, y1, x2, y2, mode="old", color=None, width=2.2, dash=None):
        c = color or PALETTE[mode]["wire"]
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{width}" stroke-linecap="round"{d}/>')

    def dot(self, x, y, mode="old", color=None, r=3.8):
        c = color or PALETTE[mode]["wire"]
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

    def gnd(self, x, y, mode="old"):
        c = PALETTE[mode]["wire"]
        self.wire(x, y, x, y + 12, color=c)
        self.wire(x - 11, y + 12, x + 11, y + 12, color=c, width=2.2)
        self.wire(x - 7, y + 17, x + 7, y + 17, color=c, width=2.0)
        self.wire(x - 3, y + 22, x + 3, y + 22, color=c, width=1.8)

    def vcc_arrow(self, x, y, label="+5V", mode="new"):
        c = PALETTE[mode]["pwr"]
        self.wire(x, y, x, y - 16, color=c, width=2.2)
        self.add(f'<polygon points="{x},{y-24} {x-6},{y-14} {x+6},{y-14}" fill="{c}"/>')
        self.text(x, y - 28, label, size=12, color=c, anchor="middle", weight="bold")

    def net_label(self, x, y, label, mode="old", color=None, anchor="middle"):
        c = color or PALETTE[mode]["net"]
        self.text(x, y, label, size=12, color=c, anchor=anchor, weight="bold")

    def res_v(self, x, y_top, y_bot, ref, val, side="right", mode="old"):
        p = PALETTE[mode]
        yc = (y_top + y_bot) / 2
        bh, bw = 36, 13
        self.wire(x, y_top, x, yc - bh / 2, mode=mode)
        self.wire(x, yc + bh / 2, x, y_bot, mode=mode)
        self.add(f'<rect x="{x - bw/2}" y="{yc - bh/2}" width="{bw}" height="{bh}" fill="{p["comp_fill"]}" stroke="{p["comp"]}" stroke-width="2.2"/>')
        dx = 12 if side == "right" else -12
        anc = "start" if side == "right" else "end"
        self.text(x + dx, yc - 2, ref, size=12, color=p["ref"], anchor=anc, weight="bold")
        self.text(x + dx, yc + 13, val, size=11, color=p["val"], anchor=anc)

    def res_h(self, x_left, x_right, y, ref, val, label_pos="top", mode="old"):
        p = PALETTE[mode]
        xc = (x_left + x_right) / 2
        bw, bh = 40, 13
        self.wire(x_left, y, xc - bw / 2, y, mode=mode)
        self.wire(xc + bw / 2, y, x_right, y, mode=mode)
        self.add(f'<rect x="{xc - bw/2}" y="{y - bh/2}" width="{bw}" height="{bh}" fill="{p["comp_fill"]}" stroke="{p["comp"]}" stroke-width="2.2"/>')
        if label_pos == "top":
            self.text(xc, y - 24, ref, size=12, color=p["ref"], anchor="middle", weight="bold")
            self.text(xc, y - 10, val, size=11, color=p["val"], anchor="middle")
        else:
            self.text(xc, y + 20, ref, size=12, color=p["ref"], anchor="middle", weight="bold")
            self.text(xc, y + 34, val, size=11, color=p["val"], anchor="middle")

    def cap_v(self, x, y_top, y_bot, ref, val, side="right", trimmer=False, mode="old"):
        p = PALETTE[mode]
        yc = (y_top + y_bot) / 2
        gap, pw = 8, 24
        self.wire(x, y_top, x, yc - gap / 2, mode=mode)
        self.wire(x, yc + gap / 2, x, y_bot, mode=mode)
        self.wire(x - pw / 2, yc - gap / 2, x + pw / 2, yc - gap / 2, color=p["comp"], width=2.6)
        self.wire(x - pw / 2, yc + gap / 2, x + pw / 2, yc + gap / 2, color=p["comp"], width=2.6)
        if trimmer:
            self.wire(x - 14, yc + 13, x + 14, yc - 13, color="#DC2626", width=1.8)
            self.add(f'<polygon points="{x+16},{yc-15} {x+9},{yc-13} {x+13},{yc-8}" fill="#DC2626"/>')
        dx = 16 if side == "right" else -16
        anc = "start" if side == "right" else "end"
        self.text(x + dx, yc - 2, ref, size=12, color=p["ref"], anchor=anc, weight="bold")
        self.text(x + dx, yc + 13, val, size=11, color=p["val"], anchor=anc)

    def cap_h(self, x_left, x_right, y, ref, val, mode="old", label_pos="top"):
        p = PALETTE[mode]
        xc = (x_left + x_right) / 2
        gap, ph = 8, 24
        self.wire(x_left, y, xc - gap / 2, y, mode=mode)
        self.wire(xc + gap / 2, y, x_right, y, mode=mode)
        self.wire(xc - gap / 2, y - ph / 2, xc - gap / 2, y + ph / 2, color=p["comp"], width=2.6)
        self.wire(xc + gap / 2, y - ph / 2, xc + gap / 2, y + ph / 2, color=p["comp"], width=2.6)
        if label_pos == "top":
            self.text(xc, y - 28, ref, size=12, color=p["ref"], anchor="middle", weight="bold")
            self.text(xc, y - 14, val, size=11, color=p["val"], anchor="middle")
        else:
            self.text(xc, y + 24, ref, size=12, color=p["ref"], anchor="middle", weight="bold")
            self.text(xc, y + 38, val, size=11, color=p["val"], anchor="middle")

    def ind_v(self, x, y_top, y_bot, ref, val, side="left", mode="old"):
        p = PALETTE[mode]
        yc = (y_top + y_bot) / 2
        h_coil = 52
        r_arc = h_coil / 8.0
        y0 = yc - h_coil / 2
        self.wire(x, y_top, x, y0, mode=mode)
        self.wire(x, y0 + h_coil, x, y_bot, mode=mode)
        d = f"M {x} {y0} "
        for i in range(4):
            ny = y0 + (i + 1) * (h_coil / 4.0)
            d += f"A {r_arc+3} {r_arc} 0 0 1 {x} {ny} "
        self.add(f'<path d="{d}" fill="none" stroke="{p["comp"]}" stroke-width="2.4"/>')
        dx = 16 if side == "right" else -16
        anc = "start" if side == "right" else "end"
        self.text(x + dx, yc - 2, ref, size=12.5, color=p["ref"], anchor=anc, weight="bold")
        self.text(x + dx, yc + 14, val, size=11, color=p["val"], anchor=anc)

    def ind_h(self, x_left, x_right, y, ref, val, bead=False, mode="old"):
        p = PALETTE[mode]
        xc = (x_left + x_right) / 2
        if bead:
            bw, bh = 42, 16
            self.wire(x_left, y, xc - bw / 2, y, color=p["pwr"], width=2.4)
            self.wire(xc + bw / 2, y, x_right, y, color=p["pwr"], width=2.4)
            self.add(f'<rect x="{xc - bw/2}" y="{y - bh/2}" width="{bw}" height="{bh}" rx="3" fill="#FEF3C7" stroke="#9A3412" stroke-width="2.2"/>')
            self.wire(xc - bw / 2 + 7, y - bh / 2, xc + bw / 2 - 7, y + bh / 2, color="#9A3412", width=1.8)
            self.text(xc, y - 26, ref, size=12, color="#9A3412", anchor="middle", weight="bold")
            self.text(xc, y - 12, val, size=10.8, color="#78350F", anchor="middle")
        else:
            w_coil = 52
            r_arc = w_coil / 8.0
            x0 = xc - w_coil / 2
            self.wire(x_left, y, x0, y, mode=mode)
            self.wire(x0 + w_coil, y, x_right, y, mode=mode)
            d = f"M {x0} {y} "
            for i in range(4):
                nx = x0 + (i + 1) * (w_coil / 4.0)
                d += f"A {r_arc} {r_arc+3} 0 0 1 {nx} {y} "
            self.add(f'<path d="{d}" fill="none" stroke="{p["comp"]}" stroke-width="2.4"/>')
            self.text(xc, y - 28, ref, size=12, color=p["ref"], anchor="middle", weight="bold")
            self.text(xc, y - 14, val, size=11, color=p["val"], anchor="middle")

    def xtal_v(self, x, y_top, y_bot, ref, val, sub="", side="left", mode="new"):
        p = PALETTE[mode]
        yc = (y_top + y_bot) / 2
        self.wire(x, y_top, x, yc - 15, mode=mode)
        self.wire(x, yc + 15, x, y_bot, mode=mode)
        self.wire(x - 14, yc - 15, x + 14, yc - 15, color=p["xtal"], width=2.4)
        self.wire(x - 14, yc + 15, x + 14, yc + 15, color=p["xtal"], width=2.4)
        self.add(f'<rect x="{x - 11}" y="{yc - 9}" width="22" height="18" fill="{p["xtal_fill"]}" stroke="{p["xtal"]}" stroke-width="2.2"/>')
        dx = -20 if side == "left" else 20
        anc = "end" if side == "left" else "start"
        self.text(x + dx, yc - 5, ref, size=12.5, color=p["xtal"], anchor=anc, weight="bold")
        self.text(x + dx, yc + 10, val, size=11, color="#374151", anchor=anc)
        if sub:
            self.text(x + dx, yc + 24, sub, size=10, color="#6B7280", anchor=anc)

    def npn(self, xb, yb, ref, val, mode="old", show_pins=False):
        p = PALETTE[mode]
        xc = xb + 34
        yc = yb - 30
        ye = yb + 30
        self.add(f'<circle cx="{xb + 21}" cy="{yb}" r="25" fill="{p["bjt_fill"]}" stroke="{p["bjt"]}" stroke-width="2.0"/>')
        self.wire(xb, yb, xb + 14, yb, color=p["bjt"], width=2.2)
        self.wire(xb + 14, yb - 14, xb + 14, yb + 14, color=p["bjt"], width=3.2)
        self.wire(xb + 14, yb - 6, xc, yb - 21, color=p["bjt"], width=2.2)
        self.wire(xc, yb - 21, xc, yc, color=p["bjt"], width=2.2)
        self.wire(xb + 14, yb + 6, xc, yb + 21, color=p["bjt"], width=2.2)
        self.wire(xc, yb + 21, xc, ye, color=p["bjt"], width=2.2)
        self.add(f'<polygon points="{xc-2},{yb+19} {xc-11},{yb+19} {xc-7},{yb+12}" fill="{p["bjt"]}"/>')
        self.text(xb + 52, yb - 5, ref, size=13, color=p["bjt"], weight="bold")
        self.text(xb + 52, yb + 11, val, size=11, color="#374151")
        if show_pins:
            self.text(xb - 6, yb - 6, "B", size=10.5, color=p["bjt"], anchor="end", weight="bold")
            self.text(xc + 8, yc + 4, "C", size=10.5, color=p["bjt"], weight="bold")
            self.text(xc + 8, ye + 2, "E", size=10.5, color=p["bjt"], weight="bold")
        return (xc, yc), (xc, ye)

    def test_point(self, x, y, label):
        self.add(f'<circle cx="{x}" cy="{y}" r="5.5" fill="#FEF08A" stroke="#CA8A04" stroke-width="1.8"/>')
        self.text(x, y + 20, label, size=10.5, color="#854D0E", anchor="middle", weight="bold")

    def connector_2pin(self, x, y, ref, title, mode="new"):
        c = "#DC2626" if mode == "new" else "#1D4ED8"
        bg = "#FEF2F2" if mode == "new" else "#EFF6FF"
        self.add(f'<rect x="{x}" y="{y}" width="54" height="68" rx="5" fill="{bg}" stroke="{c}" stroke-width="2.2"/>')
        self.add(f'<circle cx="{x+39}" cy="{y+20}" r="4.8" fill="#FFFFFF" stroke="{c}" stroke-width="1.8"/>')
        self.add(f'<circle cx="{x+39}" cy="{y+48}" r="4.8" fill="#FFFFFF" stroke="{c}" stroke-width="1.8"/>')
        self.text(x + 14, y + 24, "1", size=11.5, color=c, weight="bold")
        self.text(x + 14, y + 52, "2", size=11.5, color=c, weight="bold")
        self.text(x + 27, y - 18, ref, size=12.5, color=c, anchor="middle", weight="bold")
        self.text(x + 27, y - 4, title, size=10.5, color="#374151", anchor="middle")
        return (x + 54, y + 20), (x + 54, y + 48)

    def sma_connector(self, x, y, ref, title, mode="new"):
        c = "#DC2626" if mode == "new" else "#991B1B"
        self.add(f'<rect x="{x}" y="{y-24}" width="66" height="48" rx="5" fill="#FEF2F2" stroke="{c}" stroke-width="2.2"/>')
        self.add(f'<circle cx="{x+42}" cy="{y}" r="11" fill="#FFFFFF" stroke="{c}" stroke-width="2.2"/>')
        self.add(f'<circle cx="{x+42}" cy="{y}" r="3.8" fill="{c}"/>')
        self.wire(x, y, x + 31, y, color=c, width=2.4)
        self.text(x + 33, y - 38, ref, size=12.5, color=c, anchor="middle", weight="bold")
        self.text(x + 33, y - 26, title, size=10.5, color="#374151", anchor="middle")
        self.text(x + 33, y + 38, "Z0 = 50Ω", size=10.8, color=c, anchor="middle", weight="bold")
        self.wire(x + 20, y + 24, x + 20, y + 46, mode=mode)
        self.gnd(x + 20, y + 46, mode=mode)

    def mini_wave(self, x, y, w, h, kind="pure", title="", color="#2563EB"):
        """Draw a clean miniature oscilloscope waveform box."""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#0F172A" stroke="#334155" stroke-width="1.4"/>')
        ym = y + h / 2 + 6
        self.add(f'<line x1="{x+8}" y1="{ym}" x2="{x+w-8}" y2="{ym}" stroke="#334155" stroke-width="1" stroke-dasharray="3,3"/>')
        if title:
            self.text(x + 10, y + 16, title, size=10.5, color="#E2E8F0", weight="bold")
        pts = []
        n = 120
        amp = h * 0.28
        for i in range(n + 1):
            t = i / n
            px = x + 10 + t * (w - 20)
            theta = t * 5.0 * 2 * math.pi
            if kind == "pure":
                val = math.sin(theta)
            elif kind == "decay":
                val = math.exp(-3.2 * t) * math.sin(theta)
            elif kind == "distorted":
                val = 0.85 * math.sin(theta) + 0.24 * math.sin(2 * theta - 0.5) - 0.08 * math.sin(3 * theta)
            elif kind == "noisy":
                val = 0.85 * math.sin(theta) + 0.16 * math.sin(17 * theta) + 0.1 * math.cos(29 * theta)
            else:
                val = math.sin(theta)
            py = ym - val * amp
            pts.append(f"{px:.1f},{py:.1f}")
        self.add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="2.2"/>')

    def save(self, filename):
        path = os.path.join(OUT_DIR, filename)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">\n'
            f'<rect width="100%" height="100%" fill="#F1F5F9"/>\n'
            + "\n".join(self.els)
            + "\n</svg>\n"
        )
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"Wrote {path}")


# =============================================================================
# STEP 1: Ideal LC Tank (Matching LC最简震荡电路.png)
# =============================================================================
def gen_step01():
    s = ComicSVG(
        1040, 560, 1, 10,
        "起点：最简 LC 谐振回路（理想“电子秋千”）",
        "你已经会的基础起点：电容 C 和电感 L 互相倒腾能量，但现实世界里它很快就会停下来"
    )
    s.highlight_box(34, 106, 560, 340, "起点电路：理想 LC 谐振回路（和 LC最简震荡电路.png 一样）", mode="info")

    # Draw classic LC rectangle loop
    xL, xR, yT, yB = 130, 500, 195, 360
    s.wire(xL, yT, xL, yB, color="#1D4ED8", width=2.8)
    s.wire(xR, yT, xR, yB, color="#1D4ED8", width=2.8)
    # Top cap C
    s.cap_h(xL, xR, yT, "C（电容：存电场能）", "像秋千荡到最高点的势能", mode="old")
    # Re-draw cap wires blue to match textbook feel
    # Bottom inductor L
    s.ind_h(xL, xR, yB, "L（电感：存磁场能）", "像秋千冲过最低点的惯性动能", mode="old")

    # Current arrow on left wire
    s.add(f'<polygon points="{xL},{288} {xL-7},{272} {xL+7},{272}" fill="#DC2626"/>')
    s.text(xL - 18, 282, "I", size=18, color="#DC2626", anchor="end", weight="bold")
    s.text(315, 268, "能量在 C 与 L 之间来回倒腾", size=13.5, color="#1E3A8A", anchor="middle", weight="bold")
    s.text(315, 290, "f = 1 / (2π√LC)  →  每秒来回 2000 万次 = 20 MHz", size=12, color="#475569", anchor="middle")

    # Right side: Ideal vs Reality waveforms
    s.mini_wave(625, 114, 380, 130, kind="pure", title="理想世界（假设导线零电阻）：永远等幅振荡", color="#34D399")
    s.mini_wave(625, 266, 380, 130, kind="decay", title="现实世界（电感/导线有电阻 R）：能量耗光，迅速停振！", color="#F87171")
    s.text(815, 422, "现实中的秋千有空气阻力，不持续推就会停！", size=12.5, color="#B91C1C", anchor="middle", weight="bold")

    s.footer_bar(
        "知道了 20MHz 振荡的物理本质：电容与电感互换能量，由 LC 决定节奏。",
        "导线和元件都有损耗电阻，波形几微秒就衰减到 0 —— 需要一个“自动推手”补能量！"
    )
    s.save("step01_ideal_lc.svg")


# =============================================================================
# STEP 2: Split C -> C4/C5 + Add Q1 (Colpitts core idea)
# =============================================================================
def gen_step02():
    s = ComicSVG(
        1120, 620, 2, 10,
        "给秋千装上“自动推手”：拆分电容 + 三极管 Q1（Colpitts 核心）",
        "把原来的电容 C 拆成 C4 和 C5 串联引出抽头，再用三极管 Q1 在正确时机顺势推一把（正反馈）"
    )
    s.legend_bar(34, 96, show_old=True)

    # Left mini-diagram showing C splitting into C4 + C5
    s.callout(
        34, 126, 265, 175,
        "核心妙招：把 C 拆成两半！",
        [
            "原来 1 颗电容 C",
            "  ↓ 拆成串联的 2 颗：",
            "  C4 (33pF) + C5 (82pF)",
            "",
            "• 串联起来总容值仍是等效 C",
            "• 多出一个中间抽头 E1",
            "• 方便 Q1 抓住抽头“推秋千”！"
        ],
        bg="#EFF6FF", stroke="#60A5FA", title_color="#1D4ED8"
    )

    s.callout(
        34, 320, 265, 175,
        "三极管 Q1 是什么角色？",
        [
            "把它当成一个“电动水龙头”：",
            "• B（基极）：阀门小手柄",
            "• C（集电极）：接水源 (+5V)",
            "• E（发射极）：大水流出口",
            "",
            "B1 电压微微一抬 → Q1 立刻",
            "放水推高 E1 → 经 C4 反推 B1！"
        ],
        bg="#FFF7ED", stroke="#FB923C", title_color="#C2410C"
    )

    # Main schematic area
    # Highlight box for NEW Q1 & split C4/C5
    s.highlight_box(335, 122, 465, 390, "本步进化：Colpitts（电容三点式）正反馈核心", mode="new")

    X_L = 420
    X_C = 540
    X_Q = 640
    Y_B1 = 260
    Y_E1 = 365
    Y_GND = 465

    # L (old, from Step 1)
    s.wire(X_L, Y_B1, X_C, Y_B1, mode="old")
    s.ind_v(X_L, Y_B1, Y_GND, "L", "谐振电感", side="left", mode="old")
    s.gnd(X_L, Y_GND, mode="old")

    # C4 & C5 (new split!)
    s.dot(X_C, Y_B1, mode="new")
    s.cap_v(X_C, Y_B1, Y_E1, "C4", "33pF C0G", side="left", mode="new")
    s.dot(X_C, Y_E1, mode="new")
    s.cap_v(X_C, Y_E1, Y_GND, "C5", "82pF C0G", side="left", mode="new")
    s.gnd(X_C, Y_GND, mode="new")

    # Q1 (new!)
    s.wire(X_C, Y_B1, X_Q, Y_B1, mode="new")
    s.net_label(590, Y_B1 - 10, "B1（感知波峰）", mode="new")
    (q1_cx, q1_cy), (q1_ex, q1_ey) = s.npn(X_Q, Y_B1, "Q1", "MMBT3904", mode="new", show_pins=True)
    # Collector up to +5V (with note)
    s.vcc_arrow(q1_cx, q1_cy - 30, "+5V (电源)", mode="new")
    s.wire(q1_cx, q1_cy - 30, q1_cx, q1_cy, color="#DC2626", width=2.2)
    # Emitter to E1 node
    s.wire(q1_ex, q1_ey, q1_ex, Y_E1, mode="new")
    s.wire(X_C, Y_E1, q1_ex, Y_E1, mode="new")
    s.dot(q1_ex, Y_E1, mode="new")
    s.net_label(q1_ex + 12, Y_E1 + 5, "E1（发力推点）", mode="new", anchor="start")

    # Right side explanation of why it oscillates
    s.callout(
        825, 130, 265, 225,
        "正反馈怎么让秋千永动？",
        [
            "1. B1 电压稍微往上抬一点",
            "2. Q1 马上顺势打开阀门",
            "3. 电流从 +5V 经 Q1 冲进 E1",
            "4. E1 被推高，通过 C4 顺势",
            "   把 B1 推得更高！",
            "5. 每荡一次补一次能量，",
            "   刚好抵消全部电阻损耗！",
            "",
            "这就是经典的 Colpitts 振荡器！"
        ],
        bg="#F0FDF4", stroke="#4ADE80", title_color="#166534"
    )
    s.mini_wave(825, 376, 265, 118, kind="pure", title="原理上能补能维持等幅了，但...", color="#FBBF24")

    s.footer_bar(
        "用 C4/C5 分压抽头 + 三极管 Q1 搭出 Colpitts 正反馈回路，理论上有“自动推手”了。",
        "三极管 Q1 需要约 0.7V 开启电压才能干活！现在没给它加直流偏置电阻，它处于“睡死”状态！"
    )
    s.save("step02_split_c_colpitts.svg")


# =============================================================================
# STEP 3: Add DC Bias R1, R2, R3 for Q1
# =============================================================================
def gen_step03():
    s = ComicSVG(
        1140, 630, 3, 10,
        "给 Q1 配“直流工作餐”：加上偏置电阻 R1、R2、R3",
        "让三极管 Q1 预先微微导通（静态电流 0.73mA），随时能往大开也能往小关，通电立刻起振！"
    )
    s.legend_bar(34, 96, show_old=True)

    # Schematic coordinates
    Y_VCC = 148
    Y_B1 = 305
    Y_E1 = 395
    Y_GND = 495

    X_L = 105
    X_C = 225
    X_BIAS = 355
    X_Q = 430

    # Highlight boxes for NEW bias resistors
    s.highlight_box(292, 122, 126, 398, "新增：基极分压", mode="new")
    s.highlight_box(436, 398, 155, 122, "新增：稳流电阻", mode="new")

    # Top +5V bus
    s.wire(310, Y_VCC, 510, Y_VCC, color="#DC2626", width=2.4)
    s.text(320, Y_VCC - 10, "+5V 直流电源", size=12, color="#DC2626", weight="bold")

    # Existing L, C4, C5, Q1 (old)
    s.wire(X_L, Y_B1, X_BIAS, Y_B1, mode="old")
    s.ind_v(X_L, Y_B1, Y_GND, "L", "电感", side="left", mode="old")
    s.gnd(X_L, Y_GND, mode="old")

    s.dot(X_C, Y_B1, mode="old")
    s.cap_v(X_C, Y_B1, Y_E1, "C4", "33pF", side="left", mode="old")
    s.dot(X_C, Y_E1, mode="old")
    s.cap_v(X_C, Y_E1, Y_GND, "C5", "82pF", side="left", mode="old")
    s.gnd(X_C, Y_GND, mode="old")

    # NEW R1, R2
    s.dot(X_BIAS, Y_VCC, mode="new")
    s.res_v(X_BIAS, Y_VCC, Y_B1, "R1", "15kΩ", side="left", mode="new")
    s.dot(X_BIAS, Y_B1, mode="new")
    s.res_v(X_BIAS, Y_B1, Y_GND, "R2", "10kΩ", side="left", mode="new")
    s.gnd(X_BIAS, Y_GND, mode="new")

    # Q1 (old)
    s.wire(X_BIAS, Y_B1, X_Q, Y_B1, mode="old")
    (q1_cx, q1_cy), (q1_ex, q1_ey) = s.npn(X_Q, Y_B1, "Q1", "MMBT3904", mode="old")
    s.dot(q1_cx, Y_VCC, color="#991B1B")
    s.wire(q1_cx, Y_VCC, q1_cx, q1_cy, color="#991B1B", width=2.2)
    s.wire(q1_ex, q1_ey, q1_ex, Y_E1, mode="old")
    s.wire(X_C, Y_E1, q1_ex, Y_E1, mode="old")
    s.dot(q1_ex, Y_E1, mode="old")

    # NEW R3
    s.res_v(q1_ex, Y_E1, Y_GND, "R3", "1.8kΩ", side="right", mode="new")
    s.gnd(q1_ex, Y_GND, mode="new")

    # DC operating point pills
    s.pill(X_BIAS + 38, Y_B1 - 24, "B1 ≈ 1.98V", bg="#FEE2E2", fg="#991B1B")
    s.pill(q1_ex + 56, Y_E1 - 12, "E1 ≈ 1.32V (0.73mA)", bg="#FEE2E2", fg="#991B1B")

    # Right side: Key beginner rule "DC vs AC"
    s.callout(
        628, 122, 480, 180,
        "这 3 颗电阻各自干啥用？",
        [
            "• R1 (15kΩ) + R2 (10kΩ)：分压器！把 5V 分成 2.0V 喂给基极 B1，",
            "  相当于把三极管水龙头预先拧开一半，不会睡死也不至于顶死。",
            "• R3 (1.8kΩ)：发射极稳流电阻！固定静态电流 I = 1.32V / 1.8kΩ",
            "  = 0.73 mA（省电、低噪声，且温度变化时自动稳住不乱漂）。",
            "• 注意：实际电路里普通电感 L 对直流是短路的，所以下一步把 L",
            "  换成晶振 Y1 后，直流分压才完全不被短路（一举两得！）。"
        ],
        bg="#FFF7ED", stroke="#FB923C", title_color="#9A3412"
    )

    s.callout(
        628, 322, 480, 178,
        "新手必背心法：直流与交流“各走各的道”！",
        [
            "为什么这么多电阻电容混在一起不打架？因为它们眼里世界不同：",
            "  1. 直流电（0Hz 供电）：电容是断路（墙），只能老老实实走",
            "     R1 → R2 → Q1 → R3，专门负责给三极管“喂饱饭”。",
            "  2. 20MHz 交流电：电容 C4/C5 是通路（高速公路），高频信号",
            "     欢快地在 L(晶振) — C4 — C5 — Q1 之间来回振荡！",
            "看懂这条心法，模拟电路就通关一半了！"
        ],
        bg="#EFF6FF", stroke="#60A5FA", title_color="#1D4ED8"
    )

    s.footer_bar(
        "加上 R1/R2/R3 直流偏置，三极管 Q1 稳稳站在 0.73mA 放大区，通电就能起振！",
        "普通电感 L 太娇气：温度变 1℃ 或手靠近一下，频率就从 20.000MHz 飘到 20.3MHz！"
    )
    s.save("step03_q1_bias.svg")


# =============================================================================
# STEP 4: Replace L with Crystal Y1 + Trimmer CT1 + TP1 (Complete Stage 1 Core!)
# =============================================================================
def gen_step04():
    s = ComicSVG(
        1140, 635, 4, 10,
        "换上“超级音叉”：石英晶振 Y1 + 微调旋钮 CT1（第一级核心完工！）",
        "把普通电感 L 换成 20.000MHz 石英晶振 Y1，并串联微调电容 CT1 精调频率至小数点后多位"
    )
    s.legend_bar(34, 96, show_old=True)

    Y_VCC = 148
    Y_B1 = 295
    Y_E1 = 390
    Y_GND = 500

    X_XTAL = 185
    X_C = 310
    X_BIAS = 425
    X_Q = 485

    # Highlight box for NEW Y1 + CT1
    s.highlight_box(42, 240, 200, 285, "新增：超级音叉 + 调音钮", mode="new")

    # Top +5V
    s.wire(390, Y_VCC, 560, Y_VCC, color="#991B1B", width=2.2)
    s.text(475, Y_VCC - 10, "+5V (VCC_OSC)", size=12, color="#991B1B", anchor="middle", weight="bold")

    # NEW Y1 + CT1
    s.wire(X_XTAL, Y_B1, X_C, Y_B1, mode="new")
    s.xtal_v(X_XTAL, Y_B1, 400, "Y1", "20.000MHz", "HC-49S 18pF", side="left", mode="new")
    s.cap_v(X_XTAL, 400, Y_GND, "CT1", "10~50pF", side="left", trimmer=True, mode="new")
    s.text(X_XTAL - 16, 478, "(标称39pF)", size=10, color="#DC2626", anchor="end", weight="bold")
    s.gnd(X_XTAL, Y_GND, mode="new")

    # Old C4, C5
    s.dot(X_C, Y_B1, mode="old")
    s.cap_v(X_C, Y_B1, Y_E1, "C4", "33pF C0G", side="left", mode="old")
    s.dot(X_C, Y_E1, mode="old")
    s.cap_v(X_C, Y_E1, Y_GND, "C5", "82pF C0G", side="left", mode="old")
    s.gnd(X_C, Y_GND, mode="old")

    # Old R1, R2
    s.wire(X_C, Y_B1, X_BIAS, Y_B1, mode="old")
    s.dot(X_BIAS, Y_VCC, color="#991B1B")
    s.res_v(X_BIAS, Y_VCC, Y_B1, "R1", "15kΩ", side="left", mode="old")
    s.dot(X_BIAS, Y_B1, mode="old")
    s.res_v(X_BIAS, Y_B1, Y_GND, "R2", "10kΩ", side="left", mode="old")
    s.gnd(X_BIAS, Y_GND, mode="old")
    s.net_label(X_BIAS - 16, Y_B1 - 10, "B1", mode="old")

    # Old Q1 + R3
    s.wire(X_BIAS, Y_B1, X_Q, Y_B1, mode="old")
    (q1_cx, q1_cy), (q1_ex, q1_ey) = s.npn(X_Q, Y_B1, "Q1", "MMBT3904", mode="old")
    s.dot(q1_cx, Y_VCC, color="#991B1B")
    s.wire(q1_cx, Y_VCC, q1_cx, q1_cy, color="#991B1B", width=2.2)
    s.wire(q1_ex, q1_ey, q1_ex, Y_E1, mode="old")
    s.wire(X_C, Y_E1, q1_ex, Y_E1, mode="old")
    s.dot(q1_ex, Y_E1, mode="old")
    s.net_label(q1_ex + 16, Y_E1 - 10, "E1", mode="old")
    s.res_v(q1_ex, Y_E1, Y_GND, "R3", "1.8kΩ", side="right", mode="old")
    s.gnd(q1_ex, Y_GND, mode="old")

    # TP1 test point
    s.wire(q1_ex, Y_E1, 610, Y_E1, mode="new")
    s.wire(610, Y_E1, 610, 445, mode="new")
    s.test_point(610, 450, "TP1 (E1)")

    # Right explanation panels
    s.callout(
        662, 122, 446, 175,
        "为什么晶振 Y1 能直接替代电感 L？",
        [
            "• 物理奥秘：石英晶体在 20.000MHz 附近刚好表现为一颗",
            "  超高品质因数（Q > 20,000，是普通电感的 500 倍！）的电感！",
            "• 同时晶振对直流电是完全绝缘的，不会短路 R1/R2 偏置！",
            "• 它就像一根激光校准的钢铁音叉：只在 20.000MHz 振动，",
            "  频率稳定度瞬间从“误差 1%”提升到“误差 0.001%”！"
        ],
        bg="#F5F3FF", stroke="#A78BFA", title_color="#5B21B6"
    )

    s.callout(
        662, 314, 446, 195,
        "为什么要串联微调电容 CT1 (10~50pF)？",
        [
            "• 晶振出厂标定要求配 18pF 负载电容才会正好震在 20.0000MHz。",
            "• 但右边电路自身等效电容约 32pF（偏大，频率会偏低）。",
            "• 串联一颗可调小电容 CT1（标称 39pF）后，串联变小：",
            "    C_eff = (32 × 39) / (32 + 39) ≈ 17.6 pF ≈ 18 pF！",
            "• 用小螺丝刀拧 CT1，就像拧吉他弦钮，能把频率精准校准到",
            "  20.000000 MHz！TP1 是留给示波器偷看波形的小焊盘。",
            "★ 到这里，原图 schematic.svg 的【第一级】核心已经全懂了！"
        ],
        bg="#FFF7ED", stroke="#FB923C", title_color="#9A3412"
    )

    s.footer_bar(
        "第一级晶体振荡核心完工！起振裕量 6.9 倍，稳稳输出精准 20.0000MHz！",
        "E1 节点很娇气：直接接示波器或 50Ω 负载会吸干能量导致停振或频偏，而且幅度不够大！"
    )
    s.save("step04_crystal_ct1.svg")


# =============================================================================
# STEP 5: Add Stage 2 - Q2 Class-A Common-Emitter Buffer Amplifier
# =============================================================================
def gen_step05():
    s = ComicSVG(
        1280, 650, 5, 10,
        "请出第一位“保镖兼扩音器”：第二级共射缓冲放大级 Q2",
        "用小电容 C8 轻轻取样，再用 Q2 隔离外部负载并把 20MHz 信号线性放大 3.2 倍"
    )
    s.legend_bar(34, 96, show_old=True)

    # Left: Compact Stage 1 block (already learned!)
    s.highlight_box(34, 130, 260, 395, "第一级：Q1 晶体振荡（已完成）", mode="old")
    s.text(164, 210, "Y1 + CT1", size=14, color="#5B21B6", anchor="middle", weight="bold")
    s.text(164, 234, "C4 / C5 + R1 / R2 / R3", size=12, color="#475569", anchor="middle")
    s.text(164, 260, "Q1 (MMBT3904)", size=13, color="#92400E", anchor="middle", weight="bold")
    s.add('<rect x="64" y="295" width="200" height="72" rx="8" fill="#ECFDF5" stroke="#10B981" stroke-width="1.4"/>')
    s.text(164, 322, "输出精准 20.000 MHz", size=12.5, color="#065F46", anchor="middle", weight="bold")
    s.text(164, 345, "但娇气怕重负载，幅度较小", size=11.5, color="#047857", anchor="middle")
    s.wire(264, 390, 315, 390, mode="old")
    s.dot(294, 390, mode="old")
    s.net_label(280, 378, "E1", mode="old")

    # NEW Stage 2 Highlight Box
    s.highlight_box(315, 122, 480, 428, "本步新增：第二级 Class-A 共射缓冲放大级（Q2）", mode="new")

    Y_VCC = 148
    Y_B2 = 390
    Y_C2 = 300
    Y_E2M = 465
    Y_GND = 528

    X_B2 = 465
    X_Q2 = 520
    X_C9 = 665

    # VCC rail for Stage 2
    s.wire(440, Y_VCC, 620, Y_VCC, color="#DC2626", width=2.4)
    s.text(530, Y_VCC - 10, "VCC (+5V)", size=12, color="#DC2626", anchor="middle", weight="bold")

    # C8 coupling
    s.cap_h(315, 435, Y_B2, "C8", "68pF C0G", mode="new")
    s.wire(435, Y_B2, X_B2, Y_B2, mode="new")
    s.dot(X_B2, Y_B2, mode="new")
    s.net_label(X_B2 - 18, Y_B2 - 12, "B2", mode="new")

    # R4, R5
    s.dot(X_B2, Y_VCC, mode="new")
    s.wire(X_B2, Y_VCC, X_B2, 235, color="#DC2626")
    s.res_v(X_B2, 235, Y_B2, "R4", "15kΩ", side="left", mode="new")
    s.res_v(X_B2, Y_B2, Y_GND, "R5", "6.8kΩ", side="left", mode="new")
    s.gnd(X_B2, Y_GND, mode="new")

    # Q2
    s.wire(X_B2, Y_B2, X_Q2, Y_B2, mode="new")
    (q2_cx, q2_cy), (q2_ex, q2_ey) = s.npn(X_Q2, Y_B2, "Q2", "MMBT3904", mode="new")

    # R8 Collector load
    s.dot(q2_cx, Y_VCC, mode="new")
    s.wire(q2_cx, Y_VCC, q2_cx, 185, color="#DC2626")
    s.res_v(q2_cx, 185, Y_C2, "R8", "390Ω", side="right", mode="new")
    s.wire(q2_cx, Y_C2, q2_cx, q2_cy, mode="new")
    s.dot(q2_cx, Y_C2, mode="new")
    s.net_label(q2_cx + 18, Y_C2 - 10, "C2 (放大输出)", mode="new", anchor="start")

    # TP2 on C2
    s.wire(q2_cx, Y_C2, 745, Y_C2, mode="new")
    s.wire(710, Y_C2, 710, 240, mode="new")
    s.dot(710, Y_C2, mode="new")
    s.test_point(710, 235, "TP2 (C2)")

    # Emitter R6, R7, C9
    s.res_v(q2_ex, q2_ey, Y_E2M, "R6", "82Ω", side="left", mode="new")
    s.dot(q2_ex, Y_E2M, mode="new")
    s.res_v(q2_ex, Y_E2M, Y_GND, "R7", "120Ω", side="left", mode="new")
    s.gnd(q2_ex, Y_GND, mode="new")
    s.wire(q2_ex, Y_E2M, X_C9, Y_E2M, mode="new")
    s.cap_v(X_C9, Y_E2M, Y_GND, "C9", "100nF", side="right", mode="new")
    s.gnd(X_C9, Y_GND, mode="new")

    # Right explanation boxes
    s.callout(
        822, 126, 426, 178,
        "每个新增零件的分工",
        [
            "• C8 (68pF)：隔直轻取样！只让 20MHz 交流过来，挡住直流；",
            "  故意选小容量，像拿小勺舀一点汤，绝不惊动娇气的 Q1。",
            "• R4 (15kΩ) + R5 (6.8kΩ)：给 Q2 喂直流偏置（B2=1.56V）。",
            "• Q2 + R8 (390Ω)：经典共射放大器！基极小摆动变成集电极",
            "  大电流摆动，流过 R8 变成 3.2 倍放大电压，从 C2 送出！"
        ],
        bg="#FFF7ED", stroke="#FB923C", title_color="#9A3412"
    )

    s.callout(
        822, 322, 426, 224,
        "新手最懵的组合：为什么是 R6 + R7 // C9？",
        [
            "这叫“部分旁路负反馈”，是个超级聪明的工程设计：",
            "1. 对直流电（0Hz）：C9 是断路 → 发射极总电阻 = R6+R7",
            "   = 202Ω，稳稳固定 3.82mA 静态电流（C2 静态 3.52V）。",
            "2. 对 20MHz 交流电：C9 是短路 → 把 R7 抄近道架空，",
            "   交流只剩下 R6 = 82Ω！",
            "3. 留着 82Ω 不全短路的好处：",
            "   ① 放大倍数精准可控：Av ≈ R8 / R6 ≈ 3.2 倍且不失真",
            "   ② 输入阻抗提高到 ~650Ω，对第一级 Q1 负担极轻！"
        ],
        bg="#EFF6FF", stroke="#60A5FA", title_color="#1D4ED8"
    )

    s.footer_bar(
        "第一道保镖就位！信号放大 3.2 倍，且把前级晶振初步保护起来。",
        "Q2 输出端 C2 内阻高达 390Ω（受 R8 限制），直接接 50Ω 射频负载会被瞬间压垮（电压暴跌 88%）！"
    )
    s.save("step05_stage2_q2.svg")


# =============================================================================
# STEP 6: Add Stage 3 - Q3 Emitter Follower ("Strongman Buffer")
# =============================================================================
def gen_step06():
    s = ComicSVG(
        1280, 640, 6, 10,
        "请出“大力士搬运工”：第三级射极跟随器 Q3",
        "电压不放大（1:1 紧跟），但把输出驱动力暴增 100 倍，输出内阻从 390Ω 降到仅 6Ω！"
    )
    s.legend_bar(34, 96, show_old=True)

    # Left: Compact Stages 1 & 2
    s.highlight_box(34, 134, 290, 385, "前两级（已完成）", mode="old")
    s.add('<rect x="56" y="176" width="246" height="80" rx="8" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1.5"/>')
    s.text(179, 206, "第一级：Q1 晶体振荡", size=13, color="#166534", anchor="middle", weight="bold")
    s.text(179, 232, "20.000MHz 精准频率源", size=11.5, color="#15803D", anchor="middle")
    s.wire(179, 256, 179, 292, mode="old")
    s.add('<polygon points="179,296 173,285 185,285" fill="#475569"/>')
    s.add('<rect x="56" y="298" width="246" height="96" rx="8" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.5"/>')
    s.text(179, 326, "第二级：Q2 共射放大级", size=13, color="#1E40AF", anchor="middle", weight="bold")
    s.text(179, 350, "放大 3.2×，隔离第一级", size=11.5, color="#1D4ED8", anchor="middle")
    s.text(179, 374, "痛点：输出内阻高达 390Ω", size=11.5, color="#B91C1C", anchor="middle", weight="bold")

    # Connection out from C2
    Y_C2 = 310
    s.wire(302, Y_C2, 355, Y_C2, mode="old")
    s.net_label(332, Y_C2 - 12, "C2", mode="old")

    # NEW Stage 3 Highlight Box
    s.highlight_box(355, 122, 435, 412, "本步新增：第三级 Class-A 射极跟随器（Q3）", mode="new")

    Y_VCC = 148
    Y_B3 = 310
    Y_E3 = 405
    Y_GND = 502

    X_B3 = 505
    X_Q3 = 570

    # VCC rail
    s.wire(470, Y_VCC, 660, Y_VCC, color="#DC2626", width=2.4)
    s.text(565, Y_VCC - 10, "VCC (+5V)", size=12, color="#DC2626", anchor="middle", weight="bold")

    # C10 coupling
    s.cap_h(355, 465, Y_B3, "C10", "10nF", mode="new")
    s.wire(465, Y_B3, X_B3, Y_B3, mode="new")
    s.dot(X_B3, Y_B3, mode="new")
    s.net_label(X_B3 - 18, Y_B3 - 12, "B3", mode="new")

    # R9, R10
    s.dot(X_B3, Y_VCC, mode="new")
    s.wire(X_B3, Y_VCC, X_B3, 195, color="#DC2626")
    s.res_v(X_B3, 195, Y_B3, "R9", "4.7kΩ", side="left", mode="new")
    s.res_v(X_B3, Y_B3, Y_GND, "R10", "4.7kΩ", side="left", mode="new")
    s.gnd(X_B3, Y_GND, mode="new")

    # Q3
    s.wire(X_B3, Y_B3, X_Q3, Y_B3, mode="new")
    (q3_cx, q3_cy), (q3_ex, q3_ey) = s.npn(X_Q3, Y_B3, "Q3", "MMBT3904", mode="new")
    s.dot(q3_cx, Y_VCC, mode="new")
    s.wire(q3_cx, Y_VCC, q3_cx, q3_cy, color="#DC2626", width=2.2)

    # E3 + R11
    s.wire(q3_ex, q3_ey, q3_ex, Y_E3, mode="new")
    s.dot(q3_ex, Y_E3, mode="new")
    s.res_v(q3_ex, Y_E3, Y_GND, "R11", "120Ω", side="left", mode="new")
    s.gnd(q3_ex, Y_GND, mode="new")
    s.wire(q3_ex, Y_E3, 760, Y_E3, mode="new")
    s.net_label(705, Y_E3 - 12, "E3 (强力输出)", mode="new")

    # Pills for Q3 DC bias
    s.pill(X_B3 + 48, Y_B3 - 26, "B3 = 2.50V", bg="#FEE2E2", fg="#991B1B")
    s.pill(q3_ex + 78, Y_E3 + 28, "E3 = 1.61V (13.4mA!)", bg="#FEE2E2", fg="#991B1B")

    # Right explanation panels
    s.callout(
        815, 126, 435, 200,
        "什么是“射极跟随器”？（对比 Q2 秒懂）",
        [
            "• 仔细看接线：Q2 是从集电极 C 输出，Q3 是从发射极 E 输出！",
            "• 神奇特性：E3 的电压永远紧紧“跟着” B3 走（电压增益 ≈ 1），",
            "  就像汽车的【液压助力方向盘】：",
            "  - 输入端 B3 很轻（高阻抗），绝不累坏前级 Q2；",
            "  - 输出端 E3 力大无穷（输出内阻只有 ~6Ω！），推重负载如履平地！",
            "• 为什么静态电流设这么大（R11=120Ω → 13.4mA）？",
            "  推 50Ω 负载峰值要吃 10.7mA 电流，设 13.4mA 保证绝不“断气”削波！"
        ],
        bg="#FAF5FF", stroke="#C084FC", title_color="#6B21A8"
    )

    s.callout(
        815, 344, 435, 185,
        "买一送一的巨大红利：双重防火墙！",
        [
            "• 现在从晶振 Y1 到外界输出，中间隔着 Q2 和 Q3 两道保镖。",
            "• 实测/仿真结果：就算把最外面的输出端口在",
            "  【接 50Ω / 拔掉开路 / 直接短路】之间来回折腾，",
            "  里面 20.000000 MHz 的频率也只抖动 ±3.9 Hz（±0.195 ppm）！",
            "• 这是工业级信号源才有的抗负载牵引水平！"
        ],
        bg="#ECFDF5", stroke="#34D399", title_color="#065F46"
    )

    s.footer_bar(
        "有了大力士 Q3 驱动和双重隔离，既推得动 50Ω 重负载，又稳住了晶振频率！",
        "E3 节点带有 1.61V 直流电（不能直接捅进仪器），而且内阻 6Ω ≠ 射频标准的 50Ω！"
    )
    s.save("step06_stage3_q3.svg")


# =============================================================================
# STEP 7: Add C11 (DC block) + R12 (43Ω 50-ohm match)
# =============================================================================
def gen_step07():
    s = ComicSVG(
        1200, 600, 7, 10,
        "隔直 + 凑齐 50Ω 标准射频门面：串联 C11 与 R12",
        "只加 2 颗小零件：C11 拦住直流电压，R12 (43Ω) 与 Q3 内阻 (6Ω) 刚好凑出射频界通用标准 50Ω！"
    )
    s.legend_bar(34, 96, show_old=True)

    Y_VCC = 148
    Y_B3 = 275
    Y_E3 = 365
    Y_GND = 465

    # Existing Q3 stage (old)
    s.highlight_box(34, 122, 340, 378, "第三级前半部：Q3 射极跟随器（已有）", mode="old")
    s.wire(110, Y_VCC, 275, Y_VCC, color="#991B1B", width=2.2)
    s.text(192, Y_VCC - 10, "VCC (+5V)", size=11.5, color="#991B1B", anchor="middle", weight="bold")
    s.wire(56, Y_B3, 130, Y_B3, mode="old")
    s.dot(130, Y_B3, mode="old")
    s.dot(130, Y_VCC, color="#991B1B")
    s.res_v(130, Y_VCC, Y_B3, "R9", "4.7kΩ", side="left", mode="old")
    s.res_v(130, Y_B3, Y_GND, "R10", "4.7kΩ", side="left", mode="old")
    s.gnd(130, Y_GND, mode="old")
    s.wire(130, Y_B3, 195, Y_B3, mode="old")
    (q3_cx, q3_cy), (q3_ex, q3_ey) = s.npn(195, Y_B3, "Q3", "MMBT3904", mode="old")
    s.dot(q3_cx, Y_VCC, color="#991B1B")
    s.wire(q3_cx, Y_VCC, q3_cx, q3_cy, color="#991B1B", width=2.2)
    s.wire(q3_ex, q3_ey, q3_ex, Y_E3, mode="old")
    s.dot(q3_ex, Y_E3, mode="old")
    s.res_v(q3_ex, Y_E3, Y_GND, "R11", "120Ω", side="left", mode="old")
    s.gnd(q3_ex, Y_GND, mode="old")
    s.wire(q3_ex, Y_E3, 395, Y_E3, mode="old")
    s.net_label(320, Y_E3 - 12, "E3 (1.61V DC + 20MHz)", mode="old")

    # NEW C11 + R12 Highlight Box
    s.highlight_box(395, 250, 350, 235, "本步新增：隔直 + 50Ω 阻抗匹配", mode="new")
    s.cap_h(410, 540, Y_E3, "C11", "100nF (隔直)", mode="new")
    s.res_h(540, 710, Y_E3, "R12", "43Ω 1% (匹配)", mode="new")
    s.wire(710, Y_E3, 775, Y_E3, mode="new")
    s.net_label(760, Y_E3 - 14, "LPF_IN", mode="new")

    # Math callout directly below C11 + R12
    s.add('<rect x="415" y="405" width="310" height="62" rx="8" fill="#FEF2F2" stroke="#F87171" stroke-width="1.4"/>')
    s.text(570, 428, "精准凑出 50Ω 射频源内阻：", size=12, color="#991B1B", anchor="middle", weight="bold")
    s.text(570, 452, "Q3 内阻 (~6Ω) + R12 (43Ω) ≈ 49~50Ω！", size=13, color="#DC2626", anchor="middle", weight="bold")

    # Right side: Why we still need Step 8 (waveform is distorted!)
    s.callout(
        785, 126, 382, 162,
        "为什么要拼命凑成 50Ω？",
        [
            "• 射频界的示波器、频谱仪、同轴线缆、天线",
            "  全都是国际统一标准：50Ω！",
            "• 只有源内阻 = 线缆阻抗 = 负载 = 50Ω 时，",
            "  信号才不会在电缆里撞墙反弹（回波损耗优），",
            "  且后级 50Ω 低通滤波器才能按设计曲线工作！"
        ],
        bg="#EFF6FF", stroke="#60A5FA", title_color="#1D4ED8"
    )

    s.mini_wave(785, 306, 382, 148, kind="distorted", title="此刻测到的波形：怎么歪歪扭扭不够圆润？", color="#FB923C")
    s.text(976, 476, "原因：Q1 自限幅自带 40MHz 二次谐波 (-13 dBc) 等杂质！", size=11.5, color="#B91C1C", anchor="middle", weight="bold")

    s.footer_bar(
        "去掉了直流分量，并且精准配齐了射频标准的 50Ω 输出内阻！",
        "波形里混杂着 40MHz / 60MHz 谐波毛刺，看起来不够丝滑 —— 需要一个“高频筛子”！"
    )
    s.save("step07_match_50ohm.svg")


# =============================================================================
# STEP 8: Add Stage 4 - 5th-Order 50Ω Chebyshev LPF + SMA Connector J2 + TP3
# =============================================================================
def gen_step08():
    s = ComicSVG(
        1320, 640, 8, 10,
        "装上“高频筛子”：第四级 5 阶 50Ω 低通滤波器 + SMA 插座",
        "用 3 颗电容 + 2 颗电感组成 π-π 滤波器：放行 20MHz 正弦波，把 40MHz/60MHz 杂波全部拦杀！"
    )
    s.legend_bar(34, 96, show_old=True)

    Y_RF = 335
    Y_GND = 465

    # Left: Existing C11 + R12 feeding in
    s.highlight_box(34, 248, 255, 165, "来自第三级 Q3（已有）", mode="old")
    s.cap_h(48, 152, Y_RF, "C11", "100nF", mode="old")
    s.res_h(152, 268, Y_RF, "R12", "43Ω 1%", mode="old")
    s.wire(268, Y_RF, 325, Y_RF, mode="old")

    # NEW Stage 4 Highlight Box
    s.highlight_box(310, 198, 635, 325, "本步新增：第四级 5 阶 50Ω 切比雪夫低通滤波器 + SMA 射频输出", mode="new")

    X_C12 = 365
    X_C13 = 515
    X_C14 = 665

    s.wire(310, Y_RF, X_C12, Y_RF, mode="new")
    s.dot(X_C12, Y_RF, mode="new")
    s.net_label(X_C12 - 4, Y_RF - 24, "LPF_IN", mode="new")
    s.cap_v(X_C12, Y_RF, Y_GND, "C12", "180pF C0G", side="left", mode="new")
    s.gnd(X_C12, Y_GND, mode="new")

    s.ind_h(X_C12, X_C13, Y_RF, "L1", "470nH (Q≥40)", mode="new")
    s.dot(X_C13, Y_RF, mode="new")
    s.cap_v(X_C13, Y_RF, Y_GND, "C13", "330pF C0G", side="right", mode="new")
    s.gnd(X_C13, Y_GND, mode="new")

    s.ind_h(X_C13, X_C14, Y_RF, "L2", "470nH (Q≥40)", mode="new")
    s.dot(X_C14, Y_RF, mode="new")
    s.net_label(X_C14 + 4, Y_RF - 24, "RF_OUT", mode="new")
    s.cap_v(X_C14, Y_RF, Y_GND, "C14", "180pF C0G", side="left", mode="new")
    s.gnd(X_C14, Y_GND, mode="new")

    # SMA Connector J2
    s.wire(X_C14, Y_RF, 760, Y_RF, color="#DC2626", width=2.6)
    s.sma_connector(760, Y_RF, "J2", "SMA 50Ω", mode="new")

    # TP3 GND
    s.test_point(868, 452, "TP3 (GND)")
    s.gnd(868, 458, mode="new")

    # Quick intuition labels inside filter box
    s.pill(440, 260, "电感 L：拦高频杂波！", bg="#FEF3C7", fg="#92400E")
    s.pill(515, 506, "电容 C：把高频杂波直接排进地线 GND！", bg="#FEE2E2", fg="#991B1B")

    # Top strip: Before vs After waveform comparison
    s.mini_wave(972, 118, 315, 130, kind="distorted", title="滤波前 (LPF_IN)：歪斜波 H2=-13 dBc", color="#FB923C")
    s.add('<text x="1130" y="274" font-family="' + FONT + '" font-size="14" font-weight="bold" fill="#059669" text-anchor="middle">⬇ 经过 5 阶 23MHz 低通筛子 ⬇</text>')
    s.mini_wave(972, 288, 315, 130, kind="pure", title="滤波后 (SMA 输出)：纯净正弦波 THD=0.64%!", color="#34D399")

    s.callout(
        972, 434, 315, 96,
        "筛子过滤成绩单（截止 23MHz）",
        [
            "• 20MHz 基波：轻松过关 (-0.58 dB)",
            "• 40MHz 二次谐波：狂砍至 -43.8 dBc",
            "• 60MHz 三次谐波：消灭至 -71.4 dBc"
        ],
        bg="#ECFDF5", stroke="#34D399", title_color="#065F46"
    )

    s.footer_bar(
        "从 SMA 口拿到 0.94Vpp (+3.36dBm) 的超纯净 20MHz 50Ω 正弦波！核心信号链全通！",
        "上面那根 +5V 电源线还在“裸奔”：外部电源杂波 + Q3 大电流脉冲会顺着电源线反窜污染 Q1！"
    )
    s.save("step08_lpf_sma.svg")


# =============================================================================
# STEP 9: Add Power Filtering & Dual Ferrite Bead Isolation (Full Power Tree)
# =============================================================================
def gen_step09():
    s = ComicSVG(
        1360, 645, 9, 10,
        "最后一块拼图：建“净水厂与隔音墙”（双级磁珠电源滤波网络）",
        "这也是现实工程原理图看起来零件最多的地方！搞懂这 10 颗滤波件，你就能一眼看穿任何射频电路图"
    )
    s.legend_bar(34, 96, show_old=True)

    # Top Power Filtering Zones (NEW!)
    s.highlight_box(30, 128, 360, 290, "新增①：5V 入口净水厂 (J1, C1, FB1, C2, C3)", mode="new")
    s.highlight_box(412, 128, 320, 240, "新增②：Q1 专属静音房 (FB2, C6, C7)", mode="new")
    s.highlight_box(1025, 128, 305, 240, "新增③：Q3 随身小水壶 (C15, C16)", mode="new")

    Y_P = 205
    Y_MAIN = 165

    # Zone 1: J1 + C1 + FB1 + C2 + C3
    (p1x, p1y), (p2x, p2y) = s.connector_2pin(46, 185, "J1", "5V DC", mode="new")
    s.wire(p1x, p1y, 148, p1y, color="#DC2626", width=2.4)
    s.net_label(125, p1y - 10, "+5V_IN", mode="new")
    s.wire(p2x, p2y, 118, p2y, mode="new")
    s.wire(118, p2y, 118, 355, mode="new")
    s.gnd(118, 355, mode="new")

    s.dot(148, Y_P, mode="new")
    s.cap_v(148, Y_P, 355, "C1", "10µF 大水缸", side="right", mode="new")
    s.gnd(148, 355, mode="new")

    s.ind_h(148, 260, Y_P, "FB1", "磁珠 120Ω", bead=True, mode="new")
    s.wire(260, Y_P, 385, Y_P, color="#DC2626", width=2.4)

    s.dot(280, Y_P, mode="new")
    s.cap_v(280, Y_P, 315, "C2", "100nF", side="right", mode="new")
    s.gnd(280, 315, mode="new")

    s.dot(355, Y_P, mode="new")
    s.wire(355, Y_P, 355, 325, mode="new")
    s.cap_v(355, 325, 385, "C3", "1nF", side="left", mode="new")
    s.gnd(355, 385, mode="new")

    # Branch VCC main bus upward to Y_MAIN
    s.dot(385, Y_P, mode="new")
    s.wire(385, Y_P, 385, Y_MAIN, color="#DC2626", width=2.6)
    s.wire(385, Y_MAIN, 1255, Y_MAIN, color="#DC2626", width=2.6)
    s.net_label(860, Y_MAIN - 10, "VCC (+5V 主电源母线)", mode="new")

    # Zone 2: FB2 + C6 + C7 -> VCC_OSC
    s.wire(385, Y_P, 440, Y_P, color="#DC2626", width=2.4)
    s.ind_h(440, 550, Y_P, "FB2", "磁珠 120Ω", bead=True, mode="new")
    s.wire(550, Y_P, 695, Y_P, color="#DC2626", width=2.4)
    s.net_label(635, Y_P - 12, "VCC_OSC", mode="new")

    s.dot(575, Y_P, mode="new")
    s.cap_v(575, Y_P, 315, "C6", "100nF", side="left", mode="new")
    s.gnd(575, 315, mode="new")
    s.dot(640, Y_P, mode="new")
    s.cap_v(640, Y_P, 315, "C7", "1nF", side="right", mode="new")
    s.gnd(640, 315, mode="new")

    # Feed down to Stage 1
    s.wire(695, Y_P, 695, 420, color="#DC2626", width=2.4)
    s.add('<polygon points="695,425 689,414 701,414" fill="#DC2626"/>')

    # Feed down to Stage 2
    s.dot(865, Y_MAIN, mode="new")
    s.wire(865, Y_MAIN, 865, 420, color="#DC2626", width=2.4)
    s.add('<polygon points="865,425 859,414 871,414" fill="#DC2626"/>')

    # Zone 3: C15 + C16 -> Stage 3
    s.dot(1135, Y_MAIN, mode="new")
    s.cap_v(1135, Y_MAIN, 295, "C15", "100nF", side="left", mode="new")
    s.gnd(1135, 295, mode="new")
    s.dot(1205, Y_MAIN, mode="new")
    s.cap_v(1205, Y_MAIN, 295, "C16", "1nF", side="right", mode="new")
    s.gnd(1205, 295, mode="new")
    s.dot(1080, Y_MAIN, mode="new")
    s.wire(1080, Y_MAIN, 1080, 420, color="#DC2626", width=2.4)
    s.add('<polygon points="1080,425 1074,414 1086,414" fill="#DC2626"/>')

    # Bottom: Existing 4 stages shown as clean summary blocks
    def stage_card(x, w, title, sub, current, fill, stroke, tc):
        s.add(f'<rect x="{x}" y="428" width="{w}" height="106" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
        s.text(x + w / 2, 456, title, size=13, color=tc, anchor="middle", weight="bold")
        s.text(x + w / 2, 480, sub, size=11.2, color="#334155", anchor="middle")
        s.text(x + w / 2, 506, current, size=11.5, color="#B91C1C", anchor="middle", weight="bold")

    # Left legend explaining why 100nF + 1nF pair
    s.callout(
        30, 428, 360, 106,
        "为什么退耦电容总要 100nF + 1nF 成对？",
        [
            "• 10µF (C1)：像大水缸，管低频电源纹波。",
            "• 100nF (C2/C6/C15)：管几 MHz~30MHz 中高频。",
            "• 1nF (C3/C7/C16)：管上百 MHz 超高频毛刺！",
            "• 磁珠 FB1/FB2：放直流过，把高频杂波烧成热量！"
        ],
        bg="#EFF6FF", stroke="#60A5FA", title_color="#1D4ED8"
    )

    stage_card(412, 320, "第一级：Q1 晶体振荡核心", "最怕电源吵闹！C6/C7 还顺带提供交流地", "耗电仅 0.73 mA（独享静音房）", "#F0FDF4", "#86EFAC", "#166534")
    stage_card(754, 245, "第二级：Q2 缓冲放大", "吃主母线 VCC，放大 3.2×", "耗电 3.82 mA", "#EFF6FF", "#93C5FD", "#1E40AF")
    stage_card(1025, 305, "第三级 Q3 + 第四级 LPF", "Q3 胃口最大！C15/C16 就近供水防震动", "耗电 13.43 mA → SMA 纯净输出", "#FAF5FF", "#D8B4FE", "#6B21A8")

    # Signal flow arrows between bottom blocks
    for ax in (732, 999):
        s.wire(ax, 480, ax + 22, 480, color="#0F766E", width=2.4)
        s.add(f'<polygon points="{ax+24},480 {ax+15},474 {ax+15},486" fill="#0F766E"/>')

    s.footer_bar(
        "全部 39 颗元器件 100% 归位！电源干净、各级互不打架，总电流仅 18.9mA！",
        "马上翻到第 10 集，回头再看完整的 schematic.svg —— 你会发现每一根线都认得了！",
        next_is_final=True
    )
    s.save("step09_power_filter.svg")


if __name__ == "__main__":
    gen_step01()
    gen_step02()
    gen_step03()
    gen_step04()
    gen_step05()
    gen_step06()
    gen_step07()
    gen_step08()
    gen_step09()
    print("All 9 evolution comic SVGs generated successfully!")
