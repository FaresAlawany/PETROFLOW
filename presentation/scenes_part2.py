"""Light-Mode 3Blue1Brown Presentation — Scenes 5 to 8."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from manim import (
    BOLD,
    DOWN,
    LEFT,
    ORIGIN,
    PI,
    RIGHT,
    UL,
    UP,
    UR,
    Arc,
    Axes,
    Brace,
    Circle,
    Circumscribe,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Group,
    GrowFromCenter,
    GrowFromEdge,
    Indicate,
    LaggedStart,
    Line,
    ManimColor,
    MovingCameraScene,
    Polygon,
    Rectangle,
    ReplacementTransform,
    RoundedRectangle,
    Text,
    VGroup,
    ValueTracker,
    Write,
    always_redraw,
    smooth,
)
from manim_slides import Slide

from presentation.data_loader import load_petroflow_data
from presentation.theme_3b1b import (
    AMBER,
    AMBER_BRIGHT,
    AMBER_LIGHT,
    BG_ALT,
    BG_CARD,
    BG_PAPER,
    BORDER_SUBTLE,
    COBALT,
    COBALT_LIGHT,
    COBALT_MID,
    CRIMSON,
    CRIMSON_LIGHT,
    FONT_MONO,
    FONT_SANS,
    FONT_SERIF,
    INK_MUTED,
    INK_PRIMARY,
    INK_SECONDARY,
    PLUM,
    PLUM_LIGHT,
    TEAL,
    TEAL_LIGHT,
    animate_math,
    make_badge,
    make_callout,
    make_card,
    make_header,
    make_kpi_card,
    make_logo_badge,
    make_paper_grid,
    tex_math,
)

ASSETS_DIR = Path(__file__).resolve().parent / "assets"
TEAM_MEMBERS = [
    "Ahmed Samir Abolaila",
    "Abdelrahman Samy",
    "Roaa Mohamed Megally",
    "Fares Mohamed Abdelhamid",
]


class Scene05_RefiningBottleneck(Slide, MovingCameraScene):
    """Scene 5: Refining Capacity Contraction, Utilization Squeeze & Fuel Yield Slate."""

    def construct(self):
        self.camera.background_color = ManimColor(BG_PAPER)
        data = load_petroflow_data()

        self.add(make_paper_grid(opacity=0.40))
        header = make_header("05 · REFINING OPERATIONS", "Capacity Contraction &", "Utilization Squeeze", accent_color=CRIMSON)
        self.play(FadeIn(header, shift=DOWN * 0.12), run_time=0.7)

        # Beat 1: 5 PADD Refinery Tanks (Capacity vs Crude Inputs + Crude Import Dependency)
        padd_order = ["PADD 3", "PADD 2", "PADD 5", "PADD 1", "PADD 4"]
        padd_names = {
            "PADD 3": "Gulf Coast",
            "PADD 2": "Midwest",
            "PADD 5": "West Coast",
            "PADD 1": "East Coast",
            "PADD 4": "Rockies",
        }
        max_cap = data.padd_refining["PADD 3"]["capacity"]
        max_bar_h = 3.25
        tank_w = 1.45

        tanks = VGroup()
        for idx, pcode in enumerate(padd_order):
            info = data.padd_refining[pcode]
            cap_h = max(max_bar_h * (info["capacity"] / max_cap), 0.36)
            inp_h = cap_h * (info["util_pct"] / 100.0)
            col = CRIMSON if info["util_pct"] > 92.5 else COBALT if pcode == "PADD 3" else TEAL if pcode == "PADD 2" else PLUM

            base_y = -1.55
            outer = Rectangle(width=tank_w, height=cap_h, fill_color=BG_ALT, fill_opacity=0.95, stroke_color=INK_SECONDARY, stroke_width=1.6)
            outer.move_to([0, base_y + cap_h / 2.0, 0])
            fill_rect = Rectangle(width=tank_w - 0.08, height=inp_h, fill_color=COBALT if pcode == "PADD 3" else col, fill_opacity=0.85, stroke_width=0)
            fill_rect.align_to(outer, DOWN).shift(UP * 0.02)

            p_lbl = Text(pcode, font=FONT_SANS, weight=BOLD, font_size=15, color=INK_PRIMARY).next_to(outer, DOWN, buff=0.14)
            n_lbl = Text(padd_names[pcode], font=FONT_SANS, font_size=12, color=INK_SECONDARY).next_to(p_lbl, DOWN, buff=0.05)

            cap_txt = Text(f"{info['capacity']:,.0f} KBbl/d", font=FONT_MONO, weight=BOLD, font_size=12, color=INK_PRIMARY).next_to(outer, UP, buff=0.12)
            util_txt = Text(f"{info['util_pct']:.1f}% util", font=FONT_SANS, weight=BOLD, font_size=13, color=CRIMSON if info["util_pct"] > 91.5 else INK_SECONDARY).next_to(cap_txt, UP, buff=0.05)
            dep_badge = make_badge(f"Imp Dep: {info['import_dep_pct']:.1f}%", AMBER_LIGHT if info["import_dep_pct"] < 20 else BG_ALT, AMBER if info["import_dep_pct"] < 20 else INK_SECONDARY, 11)
            dep_badge.next_to(n_lbl, DOWN, buff=0.10)

            tanks.add(VGroup(outer, fill_rect, p_lbl, n_lbl, cap_txt, util_txt, dep_badge))

        tanks.arrange(RIGHT, buff=0.82, aligned_edge=DOWN).move_to(DOWN * 0.15)
        # Re-align tank outer bottoms cleanly so heights compare accurately
        ref_bottom = tanks[0][0].get_bottom()[1]
        for t in tanks:
            dy = ref_bottom - t[0].get_bottom()[1]
            t.shift(UP * dy)

        padd3_callout = make_callout(
            "The Gulf Coast Paradox:",
            "PADD 3 holds 54.3% of U.S. refining capacity (9,917 KBbl/d) yet relies on foreign crude for only 13.7% of inputs.",
            accent=COBALT,
        ).to_edge(DOWN, buff=0.22)

        self.play(LaggedStart(*[FadeIn(t[0]) for t in tanks], lag_ratio=0.1), run_time=0.8)
        self.play(LaggedStart(*[GrowFromEdge(t[1], DOWN) for t in tanks], lag_ratio=0.12), run_time=1.1)
        self.play(LaggedStart(*[FadeIn(VGroup(*t[2:])) for t in tanks], lag_ratio=0.1), FadeIn(padd3_callout, shift=UP * 0.12), run_time=1.0)
        self.play(Circumscribe(tanks[0][-1], color=AMBER, buff=0.08), run_time=0.8)
        self.wait(0.20)

        self.next_slide(
            notes=(
                "U.S. refining capacity averages 18,266 KBbl/d, dominated by PADD 3 (9,917 KBbl/d = 54.3%). "
                "Crucially, PADD 3's crude import dependency is just 13.7% — versus 79.7% in PADD 1 and 75.5% "
                "in PADD 2 — because domestic production and PADD 2 pipelines feed Gulf Coast crackers."
            )
        )

        # Beat 2: Quarterly Utilization Squeeze (2024 Q1 -> 2025 Q4) + Capacity Loss
        self.play(FadeOut(tanks), FadeOut(padd3_callout), run_time=0.6)

        qdf = data.quarterly_refining
        left_card = make_card(width=7.35, height=4.75, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(LEFT * 2.775 + DOWN * 0.05)
        ax_title = Text("National Refinery Utilization (2024 Q1 – 2025 Q4)", font=FONT_SANS, weight=BOLD, font_size=16, color=INK_PRIMARY)
        ax_title.move_to(left_card[-1].get_top() + DOWN * 0.35)

        axes = Axes(
            x_range=[0, 7, 1],
            y_range=[82, 98, 4],
            x_length=5.95,
            y_length=3.10,
            axis_config={"color": INK_SECONDARY, "stroke_width": 1.6, "include_tip": False, "include_ticks": False},
        ).move_to(left_card[-1].get_center() + DOWN * 0.16 + RIGHT * 0.24)

        y_ticks_5 = VGroup()
        for yv in [84, 88, 92, 96]:
            yl = Text(f"{yv}%", font=FONT_MONO, font_size=11, color=INK_SECONDARY).next_to(axes.c2p(0, yv), LEFT, buff=0.14)
            yt = Line(axes.c2p(0, yv) + LEFT * 0.06, axes.c2p(0, yv) + RIGHT * 0.06, stroke_color=INK_SECONDARY, stroke_width=1.4)
            yg = Line(axes.c2p(0, yv), axes.c2p(7, yv), stroke_color=BORDER_SUBTLE, stroke_width=0.9, stroke_opacity=0.65)
            y_ticks_5.add(yl, yt, yg)

        q_labels = VGroup()
        pts = []
        for idx, row in qdf.iterrows():
            pts.append(axes.c2p(idx, float(row["Util_Pct"])))
            xt = Line(axes.c2p(idx, 82) + DOWN * 0.06, axes.c2p(idx, 82) + UP * 0.06, stroke_color=INK_SECONDARY, stroke_width=1.4)
            ql = Text(str(row["Label"]).replace(" ", "\n"), font=FONT_SANS, font_size=10, color=INK_SECONDARY)
            ql.next_to(axes.c2p(idx, 82), DOWN, buff=0.12)
            q_labels.add(xt, ql)

        # Threshold line at 95% Saturation Zone
        ceil_line = DashedLine(axes.c2p(0, 95), axes.c2p(7, 95), color=CRIMSON, stroke_width=2.0)
        ceil_txt = Text("95% Saturation Zone", font=FONT_SANS, weight=BOLD, font_size=11, color=CRIMSON).next_to(axes.c2p(1.4, 95), UP, buff=0.06)

        util_curve = VGroup(*[Line(pts[i], pts[i + 1], stroke_color=COBALT, stroke_width=3.6) for i in range(len(pts) - 1)])
        util_dots = VGroup(*[Dot(p, radius=0.07, color=CRIMSON if qdf.iloc[i]["Util_Pct"] > 93 else COBALT) for i, p in enumerate(pts)])
        peak_tag = Text(f"{qdf['Util_Pct'].max():.1f}% Peak", font=FONT_SANS, weight=BOLD, font_size=12, color=CRIMSON).next_to(util_dots[6], UP, buff=0.10)

        # Right card: Capacity Closures & Q2 2025 PADD 3 Peak Gauge
        right_card = make_card(width=5.15, height=4.75, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(RIGHT * 3.875 + DOWN * 0.05)
        r_head = Text("2025 Capacity Contraction", font=FONT_SANS, weight=BOLD, font_size=17, color=INK_PRIMARY).move_to(right_card[-1].get_top() + DOWN * 0.36)

        # PADD 3 Peak Gauge Arc (97.3%)
        gauge_center = right_card[-1].get_center() + UP * 0.55
        arc_bg = Arc(radius=0.88, start_angle=PI, angle=-PI, stroke_color=BG_ALT, stroke_width=16).move_arc_center_to(gauge_center)
        arc_fg = Arc(radius=0.88, start_angle=PI, angle=-PI * 0.973, stroke_color=CRIMSON, stroke_width=16).move_arc_center_to(gauge_center)
        g_val = Text("97.3%", font=FONT_SANS, weight=BOLD, font_size=26, color=CRIMSON).move_to(gauge_center + UP * 0.12)
        g_sub = Text("PADD 3 Q2-2025 Load", font=FONT_SANS, font_size=12, color=INK_SECONDARY).next_to(g_val, DOWN, buff=0.06)

        cap_losses = VGroup(
            make_badge(f"PADD 3 Capacity: {data.padd_refining['PADD 3']['cap_delta']:+.0f} KBbl/d (2024→2025)", CRIMSON_LIGHT, CRIMSON, 12),
            make_badge(f"PADD 5 Capacity: {data.padd_refining['PADD 5']['cap_delta']:+.0f} KBbl/d (2024→2025)", AMBER_LIGHT, AMBER, 12),
            Text("Fewer operable barrels + steady demand\n= zero spare buffer & surging margins.", font=FONT_SANS, font_size=13, color=INK_SECONDARY),
        ).arrange(DOWN, buff=0.18).move_to(right_card[-1].get_center() + DOWN * 1.15)

        self.play(FadeIn(left_card), FadeIn(right_card), Write(ax_title), Write(r_head), Create(axes), FadeIn(y_ticks_5), FadeIn(q_labels), run_time=0.9)
        self.play(Create(ceil_line), FadeIn(ceil_txt), LaggedStart(*[Create(seg) for seg in util_curve], lag_ratio=0.12), LaggedStart(*[GrowFromCenter(d) for d in util_dots], lag_ratio=0.12), run_time=1.3)
        self.play(FadeIn(peak_tag), Create(arc_bg), Create(arc_fg), Write(g_val), FadeIn(g_sub), FadeIn(cap_losses, shift=UP * 0.1), run_time=1.2)

        self.next_slide(
            notes=(
                "Look at the physical squeeze in 2025: operable capacity contracted by 264 KBbl/d in PADD 3 "
                "and 170 KBbl/d in PADD 5. As a result, national refinery utilization climbed from 85.8% in "
                "Q1 2024 to 94.8% in Q3 2025, while PADD 3 ran at an extraordinary 97.3% in Q2 2025."
            )
        )

        # Beat 3: Refinery Output Slate -> 3-2-1 Crack Spread Derivation Link
        self.play(
            FadeOut(left_card), FadeOut(ax_title), FadeOut(axes), FadeOut(y_ticks_5), FadeOut(q_labels), FadeOut(ceil_line), FadeOut(ceil_txt),
            FadeOut(util_curve), FadeOut(util_dots), FadeOut(peak_tag),
            FadeOut(right_card), FadeOut(r_head), FadeOut(arc_bg), FadeOut(arc_fg), FadeOut(g_val), FadeOut(g_sub), FadeOut(cap_losses),
            run_time=0.7,
        )

        slate_title = Text("Refinery Output Slate (14.24B Barrels Produced) → The Physical Origin of 3-2-1", font=FONT_SANS, weight=BOLD, font_size=21, color=INK_PRIMARY).move_to(UP * 2.15)

        bar_w = 11.4
        yield_colors = {
            "Gasoline": AMBER,
            "Diesel & Distillate": COBALT,
            "Jet Fuel": TEAL,
            "Asphalt & Road Oil": PLUM,
            "Residual Fuel": CRIMSON,
            "Propane": COBALT_MID,
            "Other Products & NGLs": INK_MUTED,
        }
        slate_segs = VGroup()
        x_cur = -bar_w / 2.0
        for item in data.yield_shares:
            w = bar_w * (item["pct"] / 100.0)
            col = yield_colors[item["name"]]
            rect = Rectangle(width=w, height=0.82, fill_color=col, fill_opacity=0.90, stroke_color=BG_PAPER, stroke_width=1.5)
            rect.move_to([x_cur + w / 2.0, 0.75, 0])
            slate_segs.add(rect)
            x_cur += w

        # Legend pills below bar
        legend = VGroup()
        for item in data.yield_shares[:4]:
            col = yield_colors[item["name"]]
            badge = make_badge(f"{item['name']}: {item['pct']:.1f}%", BG_CARD, col, 13)
            legend.add(badge)
        legend.arrange(RIGHT, buff=0.25).next_to(slate_segs, DOWN, buff=0.35)

        # Brace over Gasoline (49% ~ 2 parts) + Diesel (25.5% ~ 1 part)
        gas_diesel = VGroup(slate_segs[0], slate_segs[1])
        gd_brace = Brace(gas_diesel, UP, color=INK_PRIMARY)
        gd_lbl = Text("49.0% Gasoline (~2 parts)  +  25.5% Diesel (~1 part)  ≈  3 : 2 : 1 Ratio", font=FONT_SANS, weight=BOLD, font_size=15, color=INK_PRIMARY).next_to(gd_brace, UP, buff=0.10)

        crack_preview = tex_math(
            r"\textcolor{ink}{3\ \text{Crude}} \;\longrightarrow\; \textcolor{amber}{2\ \text{Gasoline}} + \textcolor{cobalt}{1\ \text{Diesel}}",
            font_size=38,
        ).move_to(DOWN * 1.35)

        callout5 = make_callout(
            "Next Chapter:",
            "When capacity hits 95%+ utilization, that 3→2+1 yield spread turns from a physical ratio into pure refiner profit.",
            accent=AMBER,
        ).to_edge(DOWN, buff=0.24)

        self.play(Write(slate_title), LaggedStart(*[GrowFromEdge(s, LEFT) for s in slate_segs], lag_ratio=0.08), run_time=1.3)
        self.play(FadeIn(legend, shift=UP * 0.1), Create(gd_brace), FadeIn(gd_lbl), run_time=1.0)
        self.play(animate_math(crack_preview), FadeIn(callout5, shift=UP * 0.12), run_time=1.0)
        self.wait(0.15)


class Scene06_PricesAndCrackSpread(Slide, MovingCameraScene):
    """Scene 6: Benchmark Prices, OPEC Spread, 2025 Crack Inversion & LA Isolation Premium."""

    def construct(self):
        self.camera.background_color = ManimColor(BG_PAPER)
        data = load_petroflow_data()
        mdf = data.monthly_series

        self.add(make_paper_grid(opacity=0.40))
        header = make_header("06 · PRICES & ECONOMICS", "Crude Drops, Margins Expand &", "The LA Premium", accent_color=AMBER)
        self.play(FadeIn(header, shift=DOWN * 0.12), run_time=0.7)

        # Beat 1: 24-month Crude Benchmark + OPEC vs Non-OPEC Landed Cost + Country Dots
        left_card = make_card(width=7.75, height=4.85, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(LEFT * 2.575 + DOWN * 0.05)
        l_head = Text("Brent Crude vs. OPEC & Non-OPEC Landed Cost ($/BBL)", font=FONT_SANS, weight=BOLD, font_size=16, color=INK_PRIMARY)
        l_head.move_to(left_card[-1].get_top() + DOWN * 0.34)

        ax1 = Axes(
            x_range=[0, 23, 6],
            y_range=[50, 95, 10],
            x_length=6.45,
            y_length=3.18,
            axis_config={"color": INK_SECONDARY, "stroke_width": 1.6, "include_tip": False, "include_ticks": False},
        ).move_to(left_card[-1].get_center() + DOWN * 0.18 + RIGHT * 0.22)

        y_ticks_6a = VGroup()
        for yv in [50, 60, 70, 80, 90]:
            yl = Text(f"${yv}", font=FONT_MONO, font_size=11, color=INK_SECONDARY).next_to(ax1.c2p(0, yv), LEFT, buff=0.14)
            yt = Line(ax1.c2p(0, yv) + LEFT * 0.06, ax1.c2p(0, yv) + RIGHT * 0.06, stroke_color=INK_SECONDARY, stroke_width=1.4)
            yg = Line(ax1.c2p(0, yv), ax1.c2p(23, yv), stroke_color=BORDER_SUBTLE, stroke_width=0.9, stroke_opacity=0.65)
            y_ticks_6a.add(yl, yt, yg)

        x_ticks = VGroup()
        for m_idx, lbl_s in [(0, "Jan 24"), (6, "Jul 24"), (12, "Jan 25"), (18, "Jul 25"), (23, "Dec 25")]:
            xt = Line(ax1.c2p(m_idx, 50) + DOWN * 0.06, ax1.c2p(m_idx, 50) + UP * 0.06, stroke_color=INK_SECONDARY, stroke_width=1.4)
            t = Text(lbl_s, font=FONT_SANS, font_size=11, color=INK_SECONDARY).next_to(ax1.c2p(m_idx, 50), DOWN, buff=0.12)
            x_ticks.add(xt, t)

        brent_pts = [ax1.c2p(i, float(r["Brent_Crude_USD_per_BBL"])) for i, r in mdf.iterrows()]
        opec_pts = [ax1.c2p(i, float(r["OPEC_Avg_Landed_Cost_BBL"])) for i, r in mdf.iterrows()]
        nonopec_pts = [ax1.c2p(i, float(r["Non_OPEC_Avg_Landed_Cost_BBL"])) for i, r in mdf.iterrows()]

        # Shaded polygon between OPEC and Non-OPEC landed costs ($7.23 spread)
        poly_pts = opec_pts + list(reversed(nonopec_pts))
        spread_poly = Polygon(*poly_pts, fill_color=TEAL_LIGHT, fill_opacity=0.65, stroke_width=0)

        brent_line = VGroup(*[Line(brent_pts[i], brent_pts[i + 1], stroke_color=COBALT, stroke_width=3.2) for i in range(23)])
        opec_line = VGroup(*[Line(opec_pts[i], opec_pts[i + 1], stroke_color=PLUM, stroke_width=2.8) for i in range(23)])
        nonopec_line = VGroup(*[Line(nonopec_pts[i], nonopec_pts[i + 1], stroke_color=TEAL, stroke_width=2.8) for i in range(23)])

        legend1 = VGroup(
            make_badge(f"Brent ${data.avg_brent:.2f}", COBALT_LIGHT, COBALT, 11),
            make_badge(f"OPEC ${data.avg_opec_landed:.2f}", PLUM_LIGHT, PLUM, 11),
            make_badge(f"Non-OPEC ${data.avg_non_opec_landed:.2f} (-${data.opec_spread:.2f})", TEAL_LIGHT, TEAL, 11),
        ).arrange(RIGHT, buff=0.14).next_to(ax1, UP, buff=0.10)

        # Right card: Country Landed Cost Ladder aligned to +6.45 right edge
        right_card = make_card(width=4.75, height=4.85, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(RIGHT * 4.075 + DOWN * 0.05)
        r_head = Text("Avg. Landed Cost by Country", font=FONT_SANS, weight=BOLD, font_size=16, color=INK_PRIMARY).move_to(right_card[-1].get_top() + DOWN * 0.34)

        ctry_bars = VGroup()
        max_cc = 85.0
        for idx, c in enumerate(data.country_landed_costs):
            yp = 1.48 - idx * 0.47
            col = CRIMSON if c["mean"] > 78 else PLUM if c["country"] == "Saudi Arabia" else TEAL if c["country"] == "Canada" else COBALT_MID
            nm = Text(c["country"], font=FONT_SANS, weight=BOLD, font_size=13, color=INK_PRIMARY).move_to([2.55, yp, 0]).align_to([1.95, yp, 0], LEFT)
            bw = 2.05 * (c["mean"] / max_cc)
            bar = Rectangle(width=bw, height=0.21, fill_color=col, fill_opacity=0.88, stroke_width=0).move_to([3.52 + bw / 2.0, yp, 0])
            val = Text(f"${c['mean']:.2f}", font=FONT_MONO, weight=BOLD, font_size=12, color=col).next_to(bar, RIGHT, buff=0.08)
            ctry_bars.add(VGroup(nm, bar, val))

        spread_note = make_badge("Nigeria ($81.52) − Canada ($63.72) = $17.80/BBL", AMBER_LIGHT, AMBER, 11).move_to([4.075, -2.02, 0])

        self.play(FadeIn(left_card), FadeIn(right_card), Write(l_head), Write(r_head), Create(ax1), FadeIn(y_ticks_6a), FadeIn(x_ticks), FadeIn(legend1), run_time=0.9)
        self.play(FadeIn(spread_poly), Create(brent_line), Create(opec_line), Create(nonopec_line), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(cb, shift=LEFT * 0.1) for cb in ctry_bars], lag_ratio=0.1), FadeIn(spread_note), run_time=1.1)

        self.next_slide(
            notes=(
                "Brent peaked near $90 in April 2024 and fell steadily to $62.54 by December 2025. "
                "Meanwhile, Non-OPEC imports landed $7.23/BBL cheaper than OPEC on average, driven by "
                "heavy Canadian crude at $63.72 vs. Nigerian light sweet crude at $81.52."
            )
        )

        # Beat 2: The 2025 Margin Inversion (Crack Spread expands +22.2% as Crude falls)
        self.play(
            FadeOut(left_card), FadeOut(l_head), FadeOut(ax1), FadeOut(y_ticks_6a), FadeOut(x_ticks), FadeOut(legend1),
            FadeOut(spread_poly), FadeOut(brent_line), FadeOut(opec_line), FadeOut(nonopec_line),
            FadeOut(right_card), FadeOut(r_head), FadeOut(ctry_bars), FadeOut(spread_note),
            run_time=0.6,
        )

        crack_eq = tex_math(
            r"\textcolor{ink}{\mathrm{Crack}_{3\text{-}2\text{-}1}} = \frac{2\,\textcolor{amber}{P_{\mathrm{Gas}}} + 1\,\textcolor{teal}{P_{\mathrm{Diesel}}}}{3} - \textcolor{cobalt}{P_{\mathrm{Brent}}} = \mathbf{\textcolor{amber}{\$16.88/\mathrm{BBL}}}",
            font_size=34,
        ).move_to(UP * 2.15)

        left_card2 = make_card(width=7.75, height=3.85, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(LEFT * 2.575 + DOWN * 0.42)
        c_title = Text("Gulf 3-2-1 Crack Spread Trajectory ($/BBL)", font=FONT_SANS, weight=BOLD, font_size=15, color=INK_PRIMARY).move_to(left_card2[-1].get_top() + DOWN * 0.30)

        ax2 = Axes(
            x_range=[0, 23, 6],
            y_range=[9, 26, 4],
            x_length=6.45,
            y_length=2.65,
            axis_config={"color": INK_SECONDARY, "stroke_width": 1.6, "include_tip": False, "include_ticks": False},
        ).move_to(left_card2[-1].get_center() + DOWN * 0.14 + RIGHT * 0.22)

        y_ticks_6b = VGroup()
        for yv in [10, 14, 18, 22, 26]:
            yl = Text(f"${yv}", font=FONT_MONO, font_size=11, color=INK_SECONDARY).next_to(ax2.c2p(0, yv), LEFT, buff=0.14)
            yt = Line(ax2.c2p(0, yv) + LEFT * 0.06, ax2.c2p(0, yv) + RIGHT * 0.06, stroke_color=INK_SECONDARY, stroke_width=1.4)
            yg = Line(ax2.c2p(0, yv), ax2.c2p(23, yv), stroke_color=BORDER_SUBTLE, stroke_width=0.9, stroke_opacity=0.65)
            y_ticks_6b.add(yl, yt, yg)

        x_ticks2 = VGroup(*[
            VGroup(
                Line(ax2.c2p(m_idx, 9) + DOWN * 0.06, ax2.c2p(m_idx, 9) + UP * 0.06, stroke_color=INK_SECONDARY, stroke_width=1.4),
                Text(lbl_s, font=FONT_SANS, font_size=11, color=INK_SECONDARY).next_to(ax2.c2p(m_idx, 9), DOWN, buff=0.10),
            )
            for m_idx, lbl_s in [(0, "Jan 24"), (6, "Jul 24"), (12, "Jan 25"), (18, "Jul 25"), (23, "Dec 25")]
        ])

        crack_pts = [ax2.c2p(i, float(r["Crack_321"])) for i, r in mdf.iterrows()]
        crack_area_pts = crack_pts + [ax2.c2p(23, 9), ax2.c2p(0, 9)]
        crack_area = Polygon(*crack_area_pts, fill_color=AMBER_LIGHT, fill_opacity=0.60, stroke_width=0)
        crack_line = VGroup(*[Line(crack_pts[i], crack_pts[i + 1], stroke_color=AMBER, stroke_width=3.6) for i in range(23)])
        peak_dot = Dot(crack_pts[22], radius=0.08, color=CRIMSON)
        peak_lbl = Text(f"Nov 25 Peak: ${data.crack_peak:.2f}", font=FONT_SANS, weight=BOLD, font_size=12, color=CRIMSON).next_to(peak_dot, UL, buff=0.08)

        # Right-side 2024 vs 2025 Inversion Proof Card aligned to 12.90 grid
        inv_card = make_card(width=4.75, height=3.85, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(RIGHT * 4.075 + DOWN * 0.42)
        inv_items = VGroup(
            Text("The 2025 Margin Inversion", font=FONT_SANS, weight=BOLD, font_size=18, color=INK_PRIMARY),
            make_badge(f"WTI Crude: ${data.wti_2024:.2f} → ${data.wti_2025:.2f} (-14.5%)", COBALT_LIGHT, COBALT, 13),
            make_badge(f"3-2-1 Crack: ${data.crack_2024:.2f} → ${data.crack_2025:.2f} (+22.2%)", AMBER_LIGHT, AMBER, 13),
            Text(
                "Why? Tight 94.8% refinery\nutilization kept product prices\nsticky while crude input costs\ndropped > $10/BBL.",
                font=FONT_SANS,
                font_size=14,
                color=INK_SECONDARY,
                line_spacing=1.22,
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(inv_card[-1].get_center())

        self.play(animate_math(crack_eq), run_time=1.0)
        self.play(FadeIn(left_card2), Create(ax2), FadeIn(y_ticks_6b), Write(c_title), FadeIn(x_ticks2), FadeIn(inv_card), run_time=0.8)
        self.play(FadeIn(crack_area), Create(crack_line), GrowFromCenter(peak_dot), FadeIn(peak_lbl), run_time=1.3)
        self.play(LaggedStart(*[FadeIn(it, shift=LEFT * 0.1) for it in inv_items], lag_ratio=0.16), Circumscribe(inv_items[2], color=AMBER), run_time=1.2)
        self.wait(0.20)

        self.next_slide(
            notes=(
                "Here is the 2025 margin inversion: WTI crude fell 14.5% from $76.55 to $65.46, yet the "
                "Gulf 3-2-1 crack spread expanded +22.2% from $15.19 to $18.57 (peaking at $23.67 in Nov 2025). "
                "Refining bottlenecks from Scene 5 transferred crude savings directly into refiner gross margins."
            )
        )

        # Beat 3: Regional Hub Fuel Pricing & LA Isolation Tax
        self.play(
            FadeOut(crack_eq), FadeOut(left_card2), FadeOut(ax2), FadeOut(y_ticks_6b), FadeOut(c_title), FadeOut(x_ticks2),
            FadeOut(crack_area), FadeOut(crack_line), FadeOut(peak_dot), FadeOut(peak_lbl),
            FadeOut(inv_card), FadeOut(inv_items),
            run_time=0.6,
        )

        hub_title = Text("Regional Fuel Hub Pricing & The West Coast Isolation Premium", font=FONT_SANS, weight=BOLD, font_size=22, color=INK_PRIMARY).move_to(UP * 2.25)

        hubs = [
            ("Los Angeles (PADD 5)", data.avg_la_gas, data.avg_la_diesel, f"WTI Corr r = {data.corr_la_gas_wti:.2f} (Decoupled)", CRIMSON),
            ("New York (PADD 1)", data.avg_ny_gas, 99.91, "Pipeline + Tanker Fed", COBALT),
            ("Gulf Coast (PADD 3)", data.avg_gulf_gas, data.avg_gulf_diesel, f"WTI Corr r = {data.corr_gulf_gas_wti:.2f} (Benchmarked)", TEAL),
        ]
        hub_rows = VGroup()
        max_p = 105.0
        for idx, (hname, gas_p, dsl_p, note_s, col) in enumerate(hubs):
            yp = 1.05 - idx * 1.25
            card = make_card(width=12.90, height=1.02, fill_color=BG_CARD, border_color=col if idx == 0 else BORDER_SUBTLE).move_to([0, yp, 0])
            nm = Text(hname, font=FONT_SANS, weight=BOLD, font_size=16, color=INK_PRIMARY).move_to([-4.5, yp + 0.16, 0]).align_to([-6.05, yp, 0], LEFT)
            nt = Text(note_s, font=FONT_SANS, font_size=12, color=col).move_to([-4.5, yp - 0.18, 0]).align_to([-6.05, yp, 0], LEFT)

            g_w = 5.35 * (gas_p / max_p)
            d_w = 5.35 * (dsl_p / max_p)
            g_bar = Rectangle(width=g_w, height=0.22, fill_color=AMBER, fill_opacity=0.90, stroke_width=0).move_to([-1.2 + g_w / 2.0, yp + 0.16, 0])
            d_bar = Rectangle(width=d_w, height=0.22, fill_color=TEAL, fill_opacity=0.85, stroke_width=0).move_to([-1.2 + d_w / 2.0, yp - 0.16, 0])
            g_val = Text(f"Gas ${gas_p:.2f}", font=FONT_MONO, weight=BOLD, font_size=13, color=AMBER).next_to(g_bar, RIGHT, buff=0.14)
            d_val = Text(f"Diesel ${dsl_p:.2f}", font=FONT_MONO, weight=BOLD, font_size=13, color=TEAL).next_to(d_bar, RIGHT, buff=0.14)
            hub_rows.add(VGroup(card, nm, nt, g_bar, d_bar, g_val, d_val))

        la_callout = make_callout(
            "Physical Isolation = Pricing Power:",
            f"Los Angeles gasoline averages ${data.la_gulf_gas_spread:.2f}/BBL above Gulf Coast (peak +$25.16) because PADD 5 lacks crude pipeline links.",
            accent=CRIMSON,
        ).to_edge(DOWN, buff=0.24)

        self.play(Write(hub_title), LaggedStart(*[FadeIn(hr, shift=UP * 0.12) for hr in hub_rows], lag_ratio=0.18), run_time=1.3)
        self.play(FadeIn(la_callout, shift=UP * 0.12), Circumscribe(hub_rows[0], color=CRIMSON, buff=0.06), run_time=1.0)
        self.wait(0.20)


class Scene07_SupplyShockSimulator(Slide, MovingCameraScene):
    """Scene 7: Live Animated Canada Supply Shock Stress Test (0% -> 25% -> 50% -> 100%)."""

    def construct(self):
        self.camera.background_color = ManimColor(BG_PAPER)
        data = load_petroflow_data()

        self.add(make_paper_grid(opacity=0.40))
        header = make_header("07 · RISK SIMULATOR", "Supply Shock Stress Test:", "Target = Canada", accent_color=CRIMSON)
        self.play(FadeIn(header, shift=DOWN * 0.12), run_time=0.7)

        shock_tracker = ValueTracker(0.0)  # 0.0 to 1.0 (0% to 100%)

        # Top Formula + Live Slider Track aligned to 12.90 grid
        eq_shock = tex_math(
            r"\textcolor{crimson}{\Delta V_{\mathrm{shortfall}}} = \textcolor{cobalt}{V_{\mathrm{Canada}}} \times \textcolor{amber}{\alpha_{\mathrm{shock}}}",
            font_size=34,
        ).move_to(UP * 2.15)
        eq_shock.set_x(-6.45 + eq_shock.width / 2.0)

        slider_bg = Line(RIGHT * 1.05 + UP * 2.15, RIGHT * 5.45 + UP * 2.15, stroke_color=BORDER_SUBTLE, stroke_width=8.0)
        slider_label = Text("Shock Cut %", font=FONT_SANS, weight=BOLD, font_size=14, color=INK_SECONDARY).next_to(slider_bg, UP, buff=0.18).align_to(slider_bg, LEFT)

        slider_fill = always_redraw(
            lambda: Line(
                slider_bg.get_start(),
                slider_bg.get_start() + RIGHT * (4.40 * max(shock_tracker.get_value(), 0.001)),
                stroke_color=CRIMSON if shock_tracker.get_value() >= 0.49 else AMBER,
                stroke_width=8.0,
            )
        )
        slider_knob = always_redraw(
            lambda: Dot(
                slider_bg.get_start() + RIGHT * (4.40 * shock_tracker.get_value()),
                radius=0.14,
                color=CRIMSON if shock_tracker.get_value() >= 0.49 else COBALT,
            )
        )
        slider_val_txt = always_redraw(
            lambda: Text(
                f"{shock_tracker.get_value() * 100:.0f}%",
                font=FONT_MONO,
                weight=BOLD,
                font_size=22,
                color=CRIMSON if shock_tracker.get_value() >= 0.49 else COBALT,
            ).next_to(slider_bg, RIGHT, buff=0.22)
        )

        # Left Panel: National Supply Impact + Live Retention Bar aligned to -6.45
        left_card = make_card(width=5.85, height=3.85, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(LEFT * 3.525 + DOWN * 0.48)
        nat_title = Text("National Supply Impact (Base: 6.08B Bbl)", font=FONT_SANS, weight=BOLD, font_size=15, color=INK_PRIMARY).move_to(left_card[-1].get_top() + DOWN * 0.36)

        nat_metrics = always_redraw(
            lambda: VGroup(
                Text(
                    f"Shortfall: -{data.canada_total_kbbl * shock_tracker.get_value():,.0f} KBbl",
                    font=FONT_SANS,
                    weight=BOLD,
                    font_size=19,
                    color=CRIMSON if shock_tracker.get_value() > 0.01 else INK_SECONDARY,
                ),
                Text(
                    f"National Drop: -{100.0 * (data.canada_total_kbbl * shock_tracker.get_value()) / data.total_imports_kbbl:.1f}%",
                    font=FONT_SANS,
                    weight=BOLD,
                    font_size=16,
                    color=AMBER if shock_tracker.get_value() > 0.01 else TEAL,
                ),
                Text(
                    f"Post-Shock Supply: {data.total_imports_kbbl - data.canada_total_kbbl * shock_tracker.get_value():,.0f} KBbl",
                    font=FONT_SANS,
                    weight=BOLD,
                    font_size=16,
                    color=TEAL,
                ),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.20).move_to(left_card[-1].get_center() + UP * 0.42).align_to(left_card[-1], LEFT).shift(RIGHT * 0.36)
        )

        # Split bar at bottom of left card
        split_w = 5.10
        split_y = -1.65
        split_x_l = -3.525 - split_w / 2.0
        nat_ret_bar = always_redraw(
            lambda: Rectangle(
                width=max(split_w * (1.0 - (data.canada_total_kbbl * shock_tracker.get_value()) / data.total_imports_kbbl), 0.02),
                height=0.44,
                fill_color=TEAL,
                fill_opacity=0.88,
                stroke_width=0,
            ).move_to([
                split_x_l + 0.5 * split_w * (1.0 - (data.canada_total_kbbl * shock_tracker.get_value()) / data.total_imports_kbbl),
                split_y,
                0,
            ])
        )
        nat_cut_bar = always_redraw(
            lambda: Rectangle(
                width=max(split_w * ((data.canada_total_kbbl * shock_tracker.get_value()) / data.total_imports_kbbl), 0.001),
                height=0.44,
                fill_color=CRIMSON,
                fill_opacity=0.88 if shock_tracker.get_value() > 0.005 else 0.0,
                stroke_width=0,
            ).move_to([
                split_x_l + split_w - 0.5 * max(split_w * ((data.canada_total_kbbl * shock_tracker.get_value()) / data.total_imports_kbbl), 0.001),
                split_y,
                0,
            ])
        )
        split_lbl = Text("Retained Supply (Teal) vs. Import Shortfall (Crimson)", font=FONT_SANS, font_size=12, color=INK_SECONDARY).move_to([-3.525, -2.08, 0])

        # Right Panel: Regional PADD Retention Bars aligned to +6.45 with clean inner right padding
        right_card = make_card(width=6.65, height=3.85, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(RIGHT * 3.125 + DOWN * 0.48)
        reg_title = Text("PADD Supply Retained vs. Canada Shock (%)", font=FONT_SANS, weight=BOLD, font_size=15, color=INK_PRIMARY).move_to(right_card[-1].get_top() + DOWN * 0.36)

        padd_rows = ["PADD 2", "PADD 4", "PADD 1", "PADD 5", "PADD 3"]
        padd_sub = {"PADD 2": "Midwest (100% CAN)", "PADD 4": "Rockies (100% CAN)", "PADD 1": "East (29.5% CAN)", "PADD 5": "West (29.0% CAN)", "PADD 3": "Gulf (12.6% CAN)"}
        bar_max_w = 2.75
        bar_x0 = 2.35

        static_padd_labels = VGroup()
        dynamic_padd_bars = VGroup()
        for idx, pcode in enumerate(padd_rows):
            yp = 0.65 - idx * 0.62
            can_share = data.padd_imports[pcode]["canada_pct"] / 100.0
            lbl = Text(padd_sub[pcode], font=FONT_SANS, weight=BOLD, font_size=12, color=CRIMSON if can_share > 0.99 else INK_PRIMARY).move_to([0.12, yp, 0]).align_to([0.12, yp, 0], LEFT)
            bg_track = Rectangle(width=bar_max_w, height=0.28, fill_color=CRIMSON_LIGHT, fill_opacity=0.65, stroke_width=0).move_to([bar_x0 + bar_max_w / 2.0, yp, 0])
            static_padd_labels.add(VGroup(lbl, bg_track))

            def _make_ret_bar(cs=can_share, y_val=yp):
                return always_redraw(
                    lambda: Rectangle(
                        width=max(bar_max_w * max(1.0 - cs * shock_tracker.get_value(), 0.0), 0.002),
                        height=0.28,
                        fill_color=CRIMSON if (cs * shock_tracker.get_value() >= 0.45) else COBALT,
                        fill_opacity=0.90 if (1.0 - cs * shock_tracker.get_value() > 0.005) else 0.0,
                        stroke_width=0,
                    ).align_to([bar_x0, y_val, 0], LEFT).set_y(y_val)
                )

            def _make_ret_txt(cs=can_share, y_val=yp):
                return always_redraw(
                    lambda: Text(
                        f"-{cs * shock_tracker.get_value() * 100:4.1f}%",
                        font=FONT_MONO,
                        weight=BOLD,
                        font_size=12,
                        color=CRIMSON if cs * shock_tracker.get_value() > 0.2 else INK_SECONDARY,
                    ).move_to([bar_x0 + bar_max_w + 0.52, y_val, 0])
                )

            dynamic_padd_bars.add(_make_ret_bar(), _make_ret_txt())

        self.play(
            animate_math(eq_shock), FadeIn(slider_bg), FadeIn(slider_label), FadeIn(slider_fill), FadeIn(slider_knob), FadeIn(slider_val_txt),
            FadeIn(left_card), Write(nat_title), FadeIn(nat_metrics), FadeIn(nat_ret_bar), FadeIn(nat_cut_bar), FadeIn(split_lbl),
            FadeIn(right_card), Write(reg_title), FadeIn(static_padd_labels), FadeIn(dynamic_padd_bars),
            run_time=1.2,
        )
        self.wait(0.15)

        self.next_slide(
            notes=(
                "We now turn the Risk Simulator into a live continuous equation. At 0% shock, "
                "all 6.08 billion barrels of baseline supply are intact. Watch what happens as we drag the slider to 50%."
            )
        )

        # Beat 2: Animate shock slider 0% -> 50% smoothly!
        self.play(shock_tracker.animate.set_value(0.50), run_time=2.4, rate_func=smooth)
        self.play(Indicate(static_padd_labels[0][0], color=CRIMSON, scale_factor=1.10), Indicate(static_padd_labels[1][0], color=CRIMSON, scale_factor=1.10), run_time=0.8)
        self.wait(0.20)

        self.next_slide(
            notes=(
                "At a 50% Canada disruption, national imports drop 27.7% (-1.68B Bbl), matching the "
                "Risk Simulator page. Crucially, the damage is violently uneven: PADD 2 and PADD 4 lose "
                "50% of their external supply immediately, whereas Gulf Coast PADD 3 loses only 6.3%."
            )
        )

        # Beat 3: Sweep 50% -> 100% + Contingency Reality Callout
        self.play(shock_tracker.animate.set_value(1.00), run_time=1.8, rate_func=smooth)
        contingency = make_callout(
            "Contingency Reality Check:",
            f"Even at 50% shock (-1.68B Bbl), Mexico ({data.mexico_total_kbbl/1e3:.0f}M) + Saudi ({data.saudi_total_kbbl/1e3:.0f}M) + Brazil ({data.brazil_total_kbbl/1e3:.0f}M) + Iraq ({data.iraq_total_kbbl/1e3:.0f}M) total 1.04B Bbl — and cannot pipe into PADD 2/4.",
            accent=CRIMSON,
        ).to_edge(DOWN, buff=0.22)
        self.play(FadeIn(contingency, shift=UP * 0.15), run_time=0.9)


class Scene08_Synthesis(Slide, MovingCameraScene):
    """Scene 8: Four Strategic Pillars & Closing."""

    def construct(self):
        self.camera.background_color = ManimColor(BG_PAPER)
        data = load_petroflow_data()

        self.add(make_paper_grid(opacity=0.40))
        header = make_header("08 · EXECUTIVE SYNTHESIS", "Four Structural Laws of", "U.S. Petroleum Intelligence", accent_color=COBALT)
        self.play(FadeIn(header, shift=DOWN * 0.12), run_time=0.7)

        pillars = [
            (
                "01 · QUADRATIC CONCENTRATION",
                "82 Suppliers Mask Single-Partner Risk",
                f"HHI = {data.hhi_all:,.0f} (96.2% from Canada's 55.3%²).\nRose to {data.hhi_2025:,.0f} in 2025; remains {data.nodup_hhi:,.0f} even\nafter excluding flagged possible duplicates.",
                CRIMSON,
            ),
            (
                "02 · CIRCULATORY ASYMMETRY",
                "Pipelines Bind the Interior, Isolate the West",
                f"Pipelines move {data.mode_shares['Pipeline']['share_pct']:.1f}% of 9.87B Bbl. PADD 3\nrefines 54.3% w/ 13.7% import dep., while\nPADD 5 receives just 186M Bbl via pipelines.",
                COBALT,
            ),
            (
                "03 · MARGIN INVERSION",
                "Capacity Squeezes Beat Crude Declines",
                f"As WTI fell -14.5% in 2025, -358 KBbl/d PADD 3+5\ncapacity + 94.8% Q3 load lifted 3-2-1 crack spreads\n+22.2% ($15.19 → $18.57/BBL).",
                AMBER,
            ),
            (
                "04 · BIFURCATED RESILIENCE",
                "National Averages Hide Local Failure",
                "Maritime PADDs (1, 3) absorb supply shocks via\nglobal tankers; landlocked PADDs (2, 4) suffer\n100% Canadian lock-in with no pipeline bypass.",
                TEAL,
            ),
        ]

        cards = VGroup()
        for tag, title, body, col in pillars:
            c = make_card(width=6.25, height=2.28, fill_color=BG_CARD, border_color=col, stroke_width=1.8)
            rect = c[-1]
            t_tag = Text(tag, font=FONT_SANS, weight=BOLD, font_size=12, color=col)
            t_tit = Text(title, font=FONT_SANS, weight=BOLD, font_size=18, color=INK_PRIMARY)
            t_bod = Text(body, font=FONT_SANS, font_size=14, color=INK_SECONDARY, line_spacing=1.22)
            if t_bod.width > 5.65:
                t_bod.scale_to_fit_width(5.65)
            txt_blk = VGroup(t_tag, t_tit, t_bod).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            txt_blk.move_to(rect.get_center()).align_to(rect, LEFT).shift(RIGHT * 0.28)
            cards.add(VGroup(c, txt_blk))

        cards.arrange_in_grid(rows=2, cols=2, buff=(0.40, 0.38)).move_to(DOWN * 0.15)
        self.play(LaggedStart(*[FadeIn(card, shift=UP * 0.15) for card in cards], lag_ratio=0.18), run_time=1.5)

        self.next_slide(
            notes=(
                "To synthesize: four structural laws govern the 2024-2025 U.S. petroleum network — "
                "quadratic supplier concentration, asymmetric pipeline circulation, capacity-driven "
                "margin inversion, and bifurcated regional shock resilience."
            )
        )

        # Beat 2: Closing Attribution Card with subtle dual-logo badges & symmetric 2x2 team credits
        self.play(FadeOut(cards, scale=0.95), run_time=0.6)

        closing_card = make_card(width=11.6, height=5.15, fill_color=BG_CARD, border_color=COBALT, stroke_width=2.0).move_to(DOWN * 0.35)
        c_title = Text("U.S. Petroleum Supply Chain Intelligence", font=FONT_SANS, weight=BOLD, font_size=30, color=INK_PRIMARY)
        c_sub = Text("Concentration, Bottlenecks & Price Transmission Across EIA 2024–2025", font=FONT_SERIF, font_size=15, color=COBALT)
        c_meta = make_badge("6 Fact Tables · 4 Dimensions · 44,210 Audited EIA Records · 2024–2025", AMBER_LIGHT, AMBER, 11)

        c_team_lbl = Text("PROJECT TEAM", font=FONT_SANS, weight=BOLD, font_size=11, color=AMBER)
        c_accents = [COBALT, AMBER, TEAL, PLUM]
        c_team_cards = VGroup()
        for idx, (name, col) in enumerate(zip(TEAM_MEMBERS, c_accents), start=1):
            tc = RoundedRectangle(
                width=4.80,
                height=0.56,
                corner_radius=0.09,
                fill_color=BG_ALT,
                fill_opacity=1.0,
                stroke_color=BORDER_SUBTLE,
                stroke_width=1.2,
            )
            bar = RoundedRectangle(
                width=0.06,
                height=0.32,
                corner_radius=0.03,
                fill_color=col,
                fill_opacity=1.0,
                stroke_width=0,
            ).move_to(tc.get_left() + RIGHT * 0.22)
            idx_t = Text(f"0{idx}", font=FONT_MONO, weight=BOLD, font_size=11, color=col)
            idx_t.move_to(tc.get_left() + RIGHT * 0.48)
            nm_t = Text(name, font=FONT_SANS, weight=BOLD, font_size=14, color=INK_PRIMARY)
            if nm_t.width > 3.80:
                nm_t.scale_to_fit_width(3.80)
            nm_t.move_to(tc.get_left() + RIGHT * 0.78, aligned_edge=LEFT)
            nm_t.set_y(tc.get_center()[1])
            c_team_cards.add(VGroup(tc, bar, idx_t, nm_t))

        c_team_cards.arrange_in_grid(rows=2, cols=2, buff=(0.36, 0.16))
        c_team_block = VGroup(c_team_lbl, c_team_cards).arrange(DOWN, buff=0.14)

        c_logo_l = make_logo_badge(ASSETS_DIR / "logo_chapter.png", badge_height=0.58, img_height=0.42, pad_x=0.12, min_width=0.64)
        c_logo_r = make_logo_badge(ASSETS_DIR / "logo_event.png", badge_height=0.58, img_height=0.32, pad_x=0.16)
        c_logos = Group(c_logo_l, c_logo_r).arrange(RIGHT, buff=0.35)

        c_text_group = VGroup(c_title, c_sub, c_meta, c_team_block).arrange(DOWN, buff=0.20)
        c_all = Group(c_text_group, c_logos).arrange(DOWN, buff=0.24).move_to(closing_card[-1].get_center())

        self.play(
            FadeIn(closing_card),
            Write(c_title),
            FadeIn(c_sub, shift=UP * 0.1),
            FadeIn(c_meta),
            FadeIn(c_team_block, shift=UP * 0.12),
            FadeIn(c_logos),
            run_time=1.3,
        )
        self.wait(0.3)
