"""Light-Mode 3Blue1Brown Presentation — Scenes 1 to 4."""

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
    AnimationGroup,
    Arrow,
    Brace,
    Circle,
    Circumscribe,
    Create,
    CurvedArrow,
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
    MoveAlongPath,
    MovingCameraScene,
    Rectangle,
    RegularPolygon,
    ReplacementTransform,
    RoundedRectangle,
    ShowPassingFlash,
    SurroundingRectangle,
    Text,
    Transform,
    TransformFromCopy,
    VGroup,
    Write,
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


class Scene01_IntroParadox(Slide, MovingCameraScene):
    """Scene 1: Title & The Diversification Illusion."""

    def construct(self):
        self.camera.background_color = ManimColor(BG_PAPER)
        data = load_petroflow_data()

        grid = make_paper_grid(opacity=0.42)
        self.add(grid)

        # Top logo header row: Organizing Chapter (left) + Event (right)
        chapter_logo = make_logo_badge(
            ASSETS_DIR / "logo_chapter.png",
            badge_height=0.82,
            img_height=0.60,
            pad_x=0.16,
            min_width=0.88,
        )
        chapter_logo.move_to(UP * 3.25).set_x(-6.45 + chapter_logo.width / 2.0)

        event_logo = make_logo_badge(
            ASSETS_DIR / "logo_event.png",
            badge_height=0.82,
            img_height=0.46,
            pad_x=0.22,
        )
        event_logo.move_to(UP * 3.25).set_x(6.45 - event_logo.width / 2.0)

        top_meta = Text(
            "U.S. PETROLEUM SUPPLY CHAIN INTELLIGENCE  ·  2024–2025",
            font=FONT_MONO,
            font_size=12,
            color=INK_SECONDARY,
        ).move_to([0.0, 3.25, 0])
        # Clean horizontal divider beneath dual-logo header bar
        top_rule = Line([-6.45, 2.68, 0], [6.45, 2.68, 0], stroke_color=BORDER_SUBTLE, stroke_width=1.4)

        # Hero Title Block (no synthetic emblem, pure 3b1b typographic hierarchy)
        title_kicker = make_badge("CRUDE2CODE COMPETITION · EXECUTIVE BRIEFING", AMBER_LIGHT, AMBER, font_size=12)
        title_main = Text("U.S. Petroleum Supply Chain", font=FONT_SANS, weight=BOLD, font_size=42, color=INK_PRIMARY)
        title_lead2 = Text(
            "Concentration, Bottlenecks & Price Transmission",
            font=FONT_SANS,
            weight=BOLD,
            font_size=23,
            color=COBALT,
        )
        title_sub = Text(
            "Empirical Risk Intelligence Across 44,210 Shipments, 6 Fact Tables & 4 Dimensions",
            font=FONT_SERIF,
            font_size=16,
            color=INK_SECONDARY,
        )
        title_pill = make_badge("EIA VERIFIED · 2024–2025 · 100% REPRODUCIBLE AUDIT", COBALT_LIGHT, COBALT, font_size=12)
        title_block = VGroup(title_kicker, title_main, title_lead2, title_sub, title_pill).arrange(DOWN, buff=0.17)
        title_block.move_to(UP * 1.10)

        # Architectural 2x2 Project Team Grid aligned beneath hero block
        team_hdr_lbl = Text("PROJECT TEAM", font=FONT_SANS, weight=BOLD, font_size=12, color=AMBER)
        team_hdr_lbl.move_to(DOWN * 0.62)
        hdr_rule_l = Line([-5.40, -0.62, 0], [team_hdr_lbl.get_left()[0] - 0.25, -0.62, 0], stroke_color=BORDER_SUBTLE, stroke_width=1.3)
        hdr_rule_r = Line([team_hdr_lbl.get_right()[0] + 0.25, -0.62, 0], [5.40, -0.62, 0], stroke_color=BORDER_SUBTLE, stroke_width=1.3)

        member_accents = [COBALT, AMBER, TEAL, PLUM]
        member_cards = VGroup()
        for idx, (name, col) in enumerate(zip(TEAM_MEMBERS, member_accents), start=1):
            m_card = make_card(width=5.18, height=0.84, fill_color=BG_CARD, border_color=BORDER_SUBTLE, corner_radius=0.12)
            m_rect = m_card[-1]
            accent_bar = RoundedRectangle(
                width=0.08,
                height=0.46,
                corner_radius=0.04,
                fill_color=col,
                fill_opacity=1.0,
                stroke_width=0,
            ).move_to(m_rect.get_left() + RIGHT * 0.28)
            idx_lbl = Text(f"0{idx}", font=FONT_MONO, weight=BOLD, font_size=13, color=col)
            idx_lbl.move_to(m_rect.get_left() + RIGHT * 0.58)
            name_lbl = Text(name, font=FONT_SANS, weight=BOLD, font_size=17, color=INK_PRIMARY)
            if name_lbl.width > 3.95:
                name_lbl.scale_to_fit_width(3.95)
            name_lbl.move_to(m_rect.get_left() + RIGHT * 0.92, aligned_edge=LEFT)
            name_lbl.set_y(m_rect.get_center()[1])
            member_cards.add(VGroup(m_card, accent_bar, idx_lbl, name_lbl))

        member_cards.arrange_in_grid(rows=2, cols=2, buff=(0.44, 0.24)).move_to(DOWN * 1.98)
        team_block = VGroup(hdr_rule_l, team_hdr_lbl, hdr_rule_r, member_cards)

        self.play(
            FadeIn(chapter_logo, shift=DOWN * 0.1),
            FadeIn(event_logo, shift=DOWN * 0.1),
            FadeIn(top_meta),
            Create(top_rule),
            FadeIn(title_kicker, shift=DOWN * 0.1),
            Write(title_main),
            run_time=1.3,
        )
        self.play(
            FadeIn(title_lead2, shift=UP * 0.12),
            FadeIn(title_sub, shift=UP * 0.12),
            FadeIn(title_pill, shift=UP * 0.12),
            Create(hdr_rule_l),
            FadeIn(team_hdr_lbl),
            Create(hdr_rule_r),
            LaggedStart(*[FadeIn(card, shift=UP * 0.15) for card in member_cards], lag_ratio=0.10),
            run_time=1.4,
        )

        self.next_slide(
            notes=(
                "Welcome to our U.S. Petroleum Supply Chain Intelligence briefing for the Crude2Code "
                "Competition. Across 2024-2025, the U.S. imported 6.08 billion barrels across 82 countries. "
                "On the surface, 82 trading partners looks broadly diversified. Let's look closer."
            )
        )

        # Beat 2: Transition cleanly to header and reveal 4 KPI cards aligned to 12.90 grid
        header = make_header("01 · EXECUTIVE OVERVIEW", "The Diversification", "Illusion", accent_color=AMBER)
        self.play(
            FadeOut(chapter_logo),
            FadeOut(event_logo),
            FadeOut(top_meta),
            FadeOut(top_rule),
            FadeOut(team_block, shift=DOWN * 0.15),
            FadeOut(title_block, shift=UP * 0.2),
            FadeIn(header, shift=DOWN * 0.15),
            run_time=1.0,
        )

        k1 = make_kpi_card("Total Imports", f"{data.total_imports_kbbl / 1e6:.2f}B Bbl", "6,080,726 KBbl (2024–2025)", COBALT, width=3.00)
        k2 = make_kpi_card("Recorded Shipments", f"{data.total_shipments:,}", "44,210 audited EIA records", TEAL, width=3.00)
        k3 = make_kpi_card("Global Suppliers", f"{data.total_countries} Nations", "OPEC & Non-OPEC partners", AMBER, width=3.00)
        k4 = make_kpi_card("Brent Benchmark", f"${data.avg_brent:.2f}/BBL", f"Crack 3-2-1 avg ${data.avg_crack_321:.2f}", PLUM, width=3.00)
        kpi_row = VGroup(k1, k2, k3, k4).arrange(RIGHT, buff=0.30).move_to(UP * 1.45)

        self.play(LaggedStart(*[FadeIn(k, shift=UP * 0.2) for k in kpi_row], lag_ratio=0.14), run_time=1.1)

        # Paradox reveal card below KPIs aligned to 12.90 grid
        p_card = make_card(width=12.90, height=2.55, fill_color=BG_CARD, border_color=BORDER_SUBTLE)
        p_rect = p_card[-1].move_to(DOWN * 0.95)
        p_card[0].move_to(p_rect.get_center() + DOWN * 0.05 + RIGHT * 0.05)

        q_kicker = Text("THE CENTRAL PARADOX", font=FONT_SANS, weight=BOLD, font_size=15, color=CRIMSON)
        q_line1 = Text(
            "If 82 nations supply U.S. petroleum, why does the market act like a fragile monopoly?",
            font=FONT_SERIF,
            weight=BOLD,
            font_size=19,
            color=INK_PRIMARY,
        )
        if q_line1.width > 11.75:
            q_line1.scale_to_fit_width(11.75)
        facts_row = VGroup(
            make_badge(f"1 Country = {data.cr1_canada_pct:.1f}% of Imports", AMBER_LIGHT, AMBER, 15),
            make_badge("2 PADDs = 100% Single-Supplier", CRIMSON_LIGHT, CRIMSON, 15),
            make_badge("PADD 3 Refines 54.3% w/ 13.7% Import Dep.", COBALT_LIGHT, COBALT, 15),
        ).arrange(RIGHT, buff=0.25)

        p_content = VGroup(q_kicker, q_line1, facts_row).arrange(DOWN, buff=0.28).move_to(p_rect.get_center())
        self.play(FadeIn(p_card), Write(q_kicker), FadeIn(q_line1, shift=UP * 0.1), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(b, scale=0.9) for b in facts_row], lag_ratio=0.18), run_time=0.9)

        self.next_slide(
            notes=(
                "Here is the paradox driving our entire presentation: 1 country (Canada) supplies 55.3% "
                "of imports, two U.S. districts are 100% locked to it, while the Gulf Coast refines over "
                "half the nation's fuel with only 13.7% crude import dependency."
            )
        )

        # Beat 3: Highlight the thesis equation/question before transition
        callout = make_callout(
            "Our Roadmap:",
            "Audit the Galaxy Schema → Prove HHI Concentration Geometrically → Trace Domestic Arteries → Stress-Test Shocks.",
            accent=COBALT,
        ).to_edge(DOWN, buff=0.28)
        self.play(FadeIn(callout, shift=UP * 0.15), Circumscribe(facts_row, color=AMBER, buff=0.12), run_time=1.0)
        self.wait(0.2)


class Scene02_GalaxyAndAudit(Slide, MovingCameraScene):
    """Scene 2: Galaxy Schema Architecture & EIA Data Quality Audit."""

    def construct(self):
        self.camera.background_color = ManimColor(BG_PAPER)
        data = load_petroflow_data()

        self.add(make_paper_grid(opacity=0.40))
        header = make_header("02 · ARCHITECTURE & AUDIT", "Galaxy Schema &", "Data Integrity", accent_color=COBALT)
        self.play(FadeIn(header, shift=DOWN * 0.12), run_time=0.7)

        # Build 4 Conformed Dimensions (Top) + 6 Fact Tables (Bottom)
        dim_specs = [
            ("Dim_Date", "24 Months · Q1–Q4", AMBER),
            ("Dim_Regions", "PADD 1–5 + Non-PADD", COBALT),
            ("Dim_Countries", "82 Nations · OPEC/Non", TEAL),
            ("Dim_Products", "38 Raw → 6 Categories", PLUM),
        ]
        dim_nodes = VGroup()
        for name, sub, col in dim_specs:
            c = make_card(width=3.00, height=0.94, fill_color=BG_CARD, border_color=col, corner_radius=0.12, stroke_width=2.0)
            t1 = Text(name, font=FONT_MONO, weight=BOLD, font_size=15, color=col)
            t2 = Text(sub, font=FONT_SANS, font_size=12, color=INK_SECONDARY)
            lbl = VGroup(t1, t2).arrange(DOWN, buff=0.05).move_to(c[-1].get_center())
            dim_nodes.add(VGroup(c, lbl))
        dim_nodes.arrange(RIGHT, buff=0.30).move_to(UP * 1.75)

        fact_specs = [
            ("Fact_Imports", "44,210 Shipments"),
            ("Fact_Domestic_Movements", "970 Inter-PADD Flows"),
            ("Fact_Regional_Refining", "120 PADD-Months"),
            ("Fact_PADD_Monthly", "120 Supply Balances"),
            ("Fact_Monthly_Prices", "24 Price Benchmarks"),
            ("Fact_Country_Prices", "114 Landed Costs"),
        ]
        fact_nodes = VGroup()
        for name, sub in fact_specs:
            c = make_card(width=4.02, height=0.98, fill_color=BG_CARD, border_color=COBALT_MID, corner_radius=0.12)
            t1 = Text(name, font=FONT_MONO, weight=BOLD, font_size=14, color=INK_PRIMARY)
            t2 = Text(sub, font=FONT_SANS, font_size=12, color=INK_SECONDARY)
            lbl = VGroup(t1, t2).arrange(DOWN, buff=0.05).move_to(c[-1].get_center())
            fact_nodes.add(VGroup(c, lbl))
        fact_nodes.arrange_in_grid(rows=2, cols=3, buff=(0.42, 0.34)).move_to(DOWN * 0.72)

        # Constellation edges: (dim_idx, fact_idx)
        links = [
            (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5),  # Dim_Date -> all 6
            (1, 0), (1, 1), (1, 2), (1, 3),                  # Dim_Regions -> 4
            (2, 0), (2, 5),                                  # Dim_Countries -> 2
            (3, 0),                                          # Dim_Products -> Imports
        ]
        edge_lines = VGroup()
        for di, fi in links:
            col = dim_specs[di][2]
            p_start = dim_nodes[di].get_bottom() + DOWN * 0.02
            p_end = fact_nodes[fi].get_top() + UP * 0.02
            ln = Line(p_start, p_end, stroke_color=col, stroke_width=1.8, stroke_opacity=0.58)
            edge_lines.add(ln)

        schema_caption = make_callout(
            "Fact Constellation (Galaxy Schema):",
            "4 conformed dimensions link all 6 fact tables cleanly — zero direct fact-to-fact joins.",
            accent=COBALT,
        ).to_edge(DOWN, buff=0.28)

        edge_lines.set_z_index(0)
        dim_nodes.set_z_index(2)
        fact_nodes.set_z_index(2)

        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.15) for d in dim_nodes], lag_ratio=0.1), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in fact_nodes], lag_ratio=0.08), run_time=1.0)
        self.play(LaggedStart(*[Create(ln) for ln in edge_lines], lag_ratio=0.04), FadeIn(schema_caption, shift=UP * 0.1), run_time=1.2)

        self.next_slide(
            notes=(
                "This analytical architecture isn't a flat CSV. It's a 10-table Galaxy Schema: 4 conformed dimensions "
                "govern 6 fact tables spanning shipments, domestic pipelines, refining, balances, and prices."
            )
        )

        # Beat 2: Compress Galaxy Schema left, reveal EIA Data Cleaning Audit right
        schema_group = VGroup(dim_nodes, fact_nodes, edge_lines)
        self.play(
            FadeOut(schema_caption),
            schema_group.animate.scale(0.47).move_to(LEFT * 3.40 + UP * 0.15),
            run_time=1.0,
        )

        audit_card = make_card(width=6.45, height=4.95, fill_color=BG_CARD, border_color=BORDER_SUBTLE)
        audit_card.move_to(RIGHT * 3.225 + DOWN * 0.05)
        a_title = Text("EIA Cleaning & Unit Reconciliation (Meta_README)", font=FONT_SANS, weight=BOLD, font_size=17, color=INK_PRIMARY)
        a_title.move_to(audit_card[-1].get_top() + DOWN * 0.42).align_to(audit_card[-1], LEFT).shift(RIGHT * 0.28)
        if a_title.width > 5.85:
            a_title.scale_to_fit_width(5.85)

        audit_items = VGroup(
            VGroup(
                make_badge(f"{data.dq_gulf_typo_rows} rows", AMBER_LIGHT, AMBER, 12),
                Text('Fixed "Gulf Coasst" typo → "Gulf Coast"', font=FONT_SANS, font_size=14, color=INK_PRIMARY),
            ).arrange(RIGHT, buff=0.16),
            VGroup(
                make_badge(f"{data.dq_country_std_rows:,} rows", TEAL_LIGHT, TEAL, 12),
                Text('"South Korea"/"Bahamas" → 100% bloc match', font=FONT_SANS, font_size=14, color=INK_PRIMARY),
            ).arrange(RIGHT, buff=0.16),
            VGroup(
                make_badge(f"{data.dq_missing_qty_rows}+{data.dq_zero_qty_rows} rows", PLUM_LIGHT, PLUM, 12),
                Text("Preserved missing/zero qty with DQ_Flag", font=FONT_SANS, font_size=14, color=INK_PRIMARY),
            ).arrange(RIGHT, buff=0.16),
            VGroup(
                make_badge("Units Fixed", COBALT_LIGHT, COBALT, 12),
                Text("Reconciled monthly flows vs. daily rates:", font=FONT_SANS, font_size=14, color=INK_PRIMARY),
            ).arrange(RIGHT, buff=0.16),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        if audit_items.width > 5.85:
            audit_items.scale_to_fit_width(5.85)
        audit_items.next_to(a_title, DOWN, buff=0.35, aligned_edge=LEFT)

        unit_eq = tex_math(
            r"\textcolor{cobalt}{C_{\mathrm{month}}} = \textcolor{ink}{C_{\mathrm{day}}} \times \textcolor{amber}{D_{\mathrm{month}}}",
            font_size=34,
        ).next_to(audit_items, DOWN, buff=0.35).set_x(audit_card[-1].get_center()[0])

        dup_note = Text(
            f"Flagged {data.dq_possible_dup_rows:,} 'Possible duplicate' rows (96% identical-day crude) — NOT blindly dropped!",
            font=FONT_SANS,
            weight=BOLD,
            font_size=13,
            color=CRIMSON,
        ).next_to(unit_eq, DOWN, buff=0.36).set_x(audit_card[-1].get_center()[0])
        if dup_note.width > 5.85:
            dup_note.scale_to_fit_width(5.85)

        self.play(FadeIn(audit_card), Write(a_title), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(item, shift=LEFT * 0.15) for item in audit_items], lag_ratio=0.18), run_time=1.1)
        self.play(animate_math(unit_eq), FadeIn(dup_note, shift=UP * 0.1), run_time=1.0)
        self.wait(0.15)

        self.next_slide(
            notes=(
                "Every raw anomaly was documented in Meta_README: 45 Gulf Coast typos, 1,158 unmapped "
                "country labels, daily-vs-monthly unit reconciliation, and 10,061 possible duplicate "
                "crude records flagged rather than silently deleted."
            )
        )

        # Beat 3: Sensitivity Test comparing All 44,210 vs No-Duplicate 34,149 rows
        self.play(FadeOut(schema_group), FadeOut(audit_card), FadeOut(a_title), FadeOut(audit_items), FadeOut(unit_eq), FadeOut(dup_note), run_time=0.7)

        sens_title = Text(
            "Robustness Check: Including vs. Excluding 10,061 Flagged Crude Duplicates",
            font=FONT_SANS,
            weight=BOLD,
            font_size=22,
            color=INK_PRIMARY,
        ).move_to(UP * 2.15)

        left_box = make_card(width=6.25, height=3.55, fill_color=BG_CARD, border_color=COBALT).move_to(LEFT * 3.325 + DOWN * 0.15)
        right_box = make_card(width=6.25, height=3.55, fill_color=BG_CARD, border_color=TEAL).move_to(RIGHT * 3.325 + DOWN * 0.15)

        l_head = Text("ALL AUDITED ROWS (44,210)", font=FONT_SANS, weight=BOLD, font_size=16, color=COBALT).move_to(left_box[-1].get_top() + DOWN * 0.42)
        l_stats = VGroup(
            Text(f"Total Volume: {data.total_imports_kbbl / 1e6:.2f}B Bbl", font=FONT_SANS, weight=BOLD, font_size=22, color=INK_PRIMARY),
            Text(f"Canada Share: {data.cr1_canada_pct:.2f}%", font=FONT_SANS, font_size=19, color=AMBER),
            Text(f"Market HHI: {data.hhi_all:,.0f}  (> 2,500 High Risk)", font=FONT_SANS, weight=BOLD, font_size=19, color=CRIMSON),
        ).arrange(DOWN, buff=0.28).move_to(left_box[-1].get_center() + DOWN * 0.18)

        r_head = Text("EXCL. POSSIBLE DUPLICATES (34,149)", font=FONT_SANS, weight=BOLD, font_size=16, color=TEAL).move_to(right_box[-1].get_top() + DOWN * 0.42)
        r_stats = VGroup(
            Text(f"Total Volume: {data.nodup_imports_kbbl / 1e6:.2f}B Bbl", font=FONT_SANS, weight=BOLD, font_size=22, color=INK_PRIMARY),
            Text(f"Canada Share: {data.nodup_canada_pct:.2f}%", font=FONT_SANS, font_size=19, color=AMBER),
            Text(f"Market HHI: {data.nodup_hhi:,.0f}  (> 2,500 High Risk)", font=FONT_SANS, weight=BOLD, font_size=19, color=CRIMSON),
        ).arrange(DOWN, buff=0.28).move_to(right_box[-1].get_center() + DOWN * 0.18)

        verdict = make_callout(
            "Conclusion Holds:",
            "Whether possible duplicates are retained or excluded, HHI stays well above 2,500 and Canada exceeds 51%.",
            accent=TEAL,
        ).to_edge(DOWN, buff=0.28)

        self.play(Write(sens_title), FadeIn(left_box), FadeIn(right_box), run_time=0.8)
        self.play(Write(l_head), Write(r_head), FadeIn(l_stats, shift=UP * 0.15), FadeIn(r_stats, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(verdict, shift=UP * 0.15), Indicate(l_stats[2], color=CRIMSON), Indicate(r_stats[2], color=CRIMSON), run_time=0.9)
        self.wait(0.15)


class Scene03_ConcentrationHHI(Slide, MovingCameraScene):
    """Scene 3: The Quadratic Geometry of Concentration (HHI = sum s_i^2)."""

    def construct(self):
        self.camera.background_color = ManimColor(BG_PAPER)
        data = load_petroflow_data()

        self.add(make_paper_grid(opacity=0.40))
        header = make_header("03 · GLOBAL SUPPLY SOURCES", "The Quadratic Geometry of", "Concentration", accent_color=AMBER)
        self.play(FadeIn(header, shift=DOWN * 0.12), run_time=0.7)

        # Top formula + Linear share bars
        hhi_eq = tex_math(
            r"\textcolor{ink}{\mathrm{HHI}} = \sum_{i=1}^{82} \textcolor{cobalt}{s_i}^2 = \textcolor{crimson}{3{,}183}",
            font_size=40,
        ).move_to(UP * 2.15)

        q_text = Text(
            "Why does 82 suppliers yield HHI = 3,183 (above the 2,500 monopoly-risk threshold)?",
            font=FONT_SERIF,
            font_size=18,
            color=INK_SECONDARY,
        ).next_to(hhi_eq, DOWN, buff=0.20)

        # Build 100% horizontal strip [0 .. 100%] of width 10.0 units
        strip_w = 10.0
        shares = [
            ("Canada", data.cr1_canada_pct, COBALT),
            ("Mexico", data.top_countries[1]["share_pct"], AMBER),
            ("Saudi", data.top_countries[2]["share_pct"], PLUM),
            ("Brazil", data.top_countries[3]["share_pct"], TEAL),
            ("Iraq", data.top_countries[4]["share_pct"], CRIMSON),
            ("77 Others", 100.0 - data.cr5_pct, INK_MUTED),
        ]
        strip_group = VGroup()
        x_cursor = -strip_w / 2.0
        for idx, (name, pct, col) in enumerate(shares):
            seg_w = strip_w * (pct / 100.0)
            seg = Rectangle(
                width=seg_w,
                height=0.52,
                fill_color=col,
                fill_opacity=0.88,
                stroke_color=BG_PAPER,
                stroke_width=1.5,
            )
            seg.move_to([x_cursor + seg_w / 2.0, 0.25, 0])
            lbl_txt = f"{name} {pct:.1f}%" if pct > 10 else f"{pct:.1f}%"
            lbl = Text(lbl_txt, font=FONT_SANS, weight=BOLD, font_size=13 if pct > 6 else 10, color=BG_PAPER if pct > 5.5 else col)
            if pct > 5.5:
                lbl.move_to(seg.get_center())
            else:
                lbl.next_to(seg, UP, buff=0.14 if idx % 2 == 0 else 0.36)
            strip_group.add(VGroup(seg, lbl))
            x_cursor += seg_w

        strip_brace = Brace(VGroup(*[s[0] for s in strip_group]), DOWN, color=INK_SECONDARY)
        strip_b_txt = Text("Linear Market Shares Sum to 100%", font=FONT_SANS, font_size=15, color=INK_SECONDARY).next_to(strip_brace, DOWN, buff=0.10)

        self.play(animate_math(hhi_eq), FadeIn(q_text, shift=UP * 0.1), run_time=1.1)
        self.play(LaggedStart(*[GrowFromEdge(s, LEFT) for s in strip_group], lag_ratio=0.12), run_time=1.3)
        self.play(Create(strip_brace), FadeIn(strip_b_txt), run_time=0.7)

        self.next_slide(
            notes=(
                "Linearly, Canada is 55.3% and the remaining 81 countries make up 44.7%. "
                "Watch what happens when we take the HHI definition literally and square each share geometrically."
            )
        )

        # Beat 2: Geometric Area Proof! Expand segments downward into literal s_i x s_i squares!
        self.play(FadeOut(strip_brace), FadeOut(strip_b_txt), FadeOut(q_text), run_time=0.5)

        # Scale: 100% = 5.6 Manim units so a 55.33% square is ~3.10 x 3.10 units!
        unit_scale = 5.4 / 100.0
        target_y_top = 1.15
        # Move linear strip smoothly to match width=5.4 aligned left at x=-5.6
        sq_x_left = -5.6
        squares = VGroup()
        sq_labels = VGroup()
        curr_x = sq_x_left
        # Reposition strip segments first
        new_strip_targets = VGroup()
        for idx, (name, pct, col) in enumerate(shares):
            w_new = pct * unit_scale
            rect_t = Rectangle(
                width=w_new,
                height=0.38,
                fill_color=col,
                fill_opacity=0.90,
                stroke_color=BG_PAPER,
                stroke_width=1.2,
            ).move_to([curr_x + w_new / 2.0, target_y_top + 0.25, 0])
            new_strip_targets.add(rect_t)

            # Literal s_i x s_i square dropping below!
            sq = Rectangle(
                width=w_new,
                height=w_new,
                fill_color=col,
                fill_opacity=0.82 if idx == 0 else 0.78,
                stroke_color=INK_PRIMARY if idx == 0 else BG_PAPER,
                stroke_width=2.0 if idx == 0 else 1.0,
            )
            sq.move_to([curr_x + w_new / 2.0, target_y_top - w_new / 2.0, 0])
            squares.add(sq)
            curr_x += w_new

        self.play(
            *[ReplacementTransform(strip_group[i][0], new_strip_targets[i]) for i in range(len(shares))],
            *[FadeOut(strip_group[i][1]) for i in range(len(shares))],
            hhi_eq.animate.scale(0.85).to_edge(RIGHT, buff=0.75).shift(UP * 0.2),
            run_time=0.9,
        )

        # Transform copies of segments into squares
        self.play(
            *[TransformFromCopy(new_strip_targets[i], squares[i]) for i in range(len(shares))],
            run_time=1.3,
        )

        # Threshold square: 50% x 50% = 2,500 dashed boundary overlaid on Canada's square
        t_side = 50.0 * unit_scale
        thresh_sq = Rectangle(
            width=t_side,
            height=t_side,
            stroke_color=CRIMSON,
            stroke_width=2.6,
            fill_opacity=0.0,
        ).align_to(squares[0], UL)
        thresh_dashed = DashedLine(
            thresh_sq.get_corner(DOWN + LEFT),
            thresh_sq.get_corner(DOWN + RIGHT),
            color=CRIMSON,
            stroke_width=2.5,
        )
        thresh_dashed_v = DashedLine(
            thresh_sq.get_corner(UP + RIGHT),
            thresh_sq.get_corner(DOWN + RIGHT),
            color=CRIMSON,
            stroke_width=2.5,
        )
        thresh_lbl = make_badge("2,500 Threshold (50%²)", CRIMSON_LIGHT, CRIMSON, 12)
        thresh_lbl.next_to(squares[0], DOWN, buff=0.18).align_to(squares[0], LEFT)

        can_area_txt = Text("55.33² = 3,061", font=FONT_SANS, weight=BOLD, font_size=24, color=BG_PAPER).move_to(squares[0].get_center())
        can_sub_txt = Text("(96.2% of HHI)", font=FONT_SANS, weight=BOLD, font_size=15, color=AMBER_LIGHT).next_to(can_area_txt, DOWN, buff=0.10)

        # Right-side breakdown box explaining the geometric insight
        geo_card = make_card(width=5.95, height=3.35, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(RIGHT * 3.15 + DOWN * 0.55)
        g_lines = VGroup(
            Text("Quadratic Concentration Breakdown", font=FONT_SANS, weight=BOLD, font_size=20, color=INK_PRIMARY),
            tex_math(r"\textcolor{cobalt}{\mathrm{Canada:}}\ 55.33^2 = \mathbf{3{,}061.4}\ (96.2\%)", font_size=28),
            tex_math(r"\textcolor{amber}{\mathrm{Mexico:}}\ 6.80^2 = 46.2", font_size=26),
            tex_math(r"\textcolor{slate}{\mathrm{80\ Others\ Combined:}}\ \Sigma = 75.5", font_size=26),
            Line(LEFT * 2.5, RIGHT * 2.5, stroke_color=BORDER_SUBTLE, stroke_width=1.5),
            tex_math(r"\textcolor{crimson}{\mathrm{Total\ HHI}} = \mathbf{3{,}183}\ \ (> 2{,}500)", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(geo_card[-1].get_center())

        self.play(FadeIn(can_area_txt), FadeIn(can_sub_txt), Create(thresh_dashed), Create(thresh_dashed_v), FadeIn(thresh_lbl), run_time=1.0)
        self.play(FadeIn(geo_card), LaggedStart(*[FadeIn(ln, shift=LEFT * 0.15) for ln in g_lines], lag_ratio=0.14), run_time=1.3)

        self.next_slide(
            notes=(
                "That square tells the whole story: 55.33 squared equals 3,061 — Canada's single square "
                "contains 96.2% of the entire 82-country HHI and clears the 2,500 DOJ/FTC threshold by itself. "
                "The remaining 81 nations combined add just 122 points."
            )
        )

        # Beat 3: 2024 -> 2025 Trajectory & Shifting Suppliers
        self.play(
            FadeOut(new_strip_targets),
            FadeOut(squares),
            FadeOut(can_area_txt),
            FadeOut(can_sub_txt),
            FadeOut(thresh_dashed),
            FadeOut(thresh_dashed_v),
            FadeOut(thresh_lbl),
            FadeOut(geo_card),
            FadeOut(g_lines),
            FadeOut(hhi_eq),
            run_time=0.7,
        )

        yoy_title = Text("2024 → 2025 Structural Shift: Volume Fell -6.2%, Yet HHI Climbed +158 pts", font=FONT_SANS, weight=BOLD, font_size=21, color=INK_PRIMARY).move_to(UP * 2.30)

        # 2024 vs 2025 comparison pills aligned to 12.90 grid
        p24 = make_kpi_card("2024 Imports & HHI", "3.14B Bbl", f"HHI {data.hhi_2024:,.0f} · Canada {data.cr1_canada_2024_pct:.1f}%", COBALT, width=6.25, height=1.35)
        p25 = make_kpi_card("2025 Imports & HHI", "2.94B Bbl (-6.2%)", f"HHI {data.hhi_2025:,.0f} (+158) · Canada {data.cr1_canada_2025_pct:.1f}%", CRIMSON, width=6.25, height=1.35)
        p_row = VGroup(p24, p25).arrange(RIGHT, buff=0.40).move_to(UP * 1.15)

        # YoY Diverging Bar Chart for Key Suppliers
        movers = [
            ("Argentina", +93.9, TEAL),
            ("Guyana (100% Crude)", +17.3, TEAL),
            ("Korea, South (0% Crude)", +8.9, COBALT),
            ("Canada", -3.5, AMBER),
            ("Mexico", -19.3, CRIMSON),
            ("Brazil", -19.1, CRIMSON),
            ("Venezuela", -36.6, CRIMSON),
        ]
        chart_card = make_card(width=12.90, height=3.10, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(DOWN * 1.25)
        c_head = Text("Year-over-Year Import Volume Change by Supplier (2024 → 2025)", font=FONT_SANS, weight=BOLD, font_size=16, color=INK_SECONDARY)
        c_head.move_to(chart_card[-1].get_top() + DOWN * 0.30)

        zero_x = 0.2
        scale_x = 0.042
        axis_zero = Line([zero_x, -2.55, 0], [zero_x, -0.15, 0], stroke_color=INK_PRIMARY, stroke_width=1.8)
        mover_bars = VGroup()
        for idx, (cname, pct, col) in enumerate(movers):
            y_pos = -0.35 - idx * 0.35
            bw = max(abs(pct) * scale_x, 0.08)
            bx = zero_x + (bw / 2.0 if pct >= 0 else -bw / 2.0)
            bar = Rectangle(width=bw, height=0.22, fill_color=col, fill_opacity=0.88, stroke_width=0).move_to([bx, y_pos, 0])
            name_lbl = Text(cname, font=FONT_SANS, weight=BOLD, font_size=13, color=INK_PRIMARY)
            name_lbl.next_to(axis_zero, LEFT, buff=2.15).set_y(y_pos).align_to([-5.3, y_pos, 0], LEFT)
            val_lbl = Text(f"{pct:+.1f}%", font=FONT_MONO, weight=BOLD, font_size=13, color=col)
            val_lbl.next_to(bar, RIGHT if pct >= 0 else LEFT, buff=0.10)
            mover_bars.add(VGroup(name_lbl, bar, val_lbl))

        self.play(Write(yoy_title), FadeIn(p_row, shift=UP * 0.15), run_time=0.9)
        self.play(FadeIn(chart_card), Write(c_head), Create(axis_zero), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in mover_bars], lag_ratio=0.1), run_time=1.2)

        self.next_slide(
            notes=(
                "Even as total U.S. imports declined 6.2% in 2025, HHI rose from 3,108 to 3,266. "
                "Why? Legacy Latin American suppliers like Venezuela (-36.6%) and Mexico (-19.3%) fell faster "
                "than Canada (-3.5%), pushing Canada's share up to 56.1%, while Guyana (+17.3%) and South Korea "
                "(100% refined products!) gained ground."
            )
        )

        # Beat 4: Quick Corporate Buyer Spotlight callout
        buyer_callout = make_callout(
            "Top Corporate Buyers:",
            "Phillips 66 (11.9%, Canada) · Chevron (7.8%, Guyana) · Valero (7.3%, Mexico) — Top 3 control 27.0% of U.S. imports.",
            accent=COBALT,
        ).to_edge(DOWN, buff=0.24)
        self.play(FadeOut(chart_card), FadeOut(c_head), FadeOut(axis_zero), FadeOut(mover_bars), FadeIn(buyer_callout, shift=UP * 0.15), run_time=0.6)

        # Show top 6 buyers bars cleanly in middle space (no mid-word truncation!)
        clean_names = {
            "Phillips 66 Co": "Phillips 66 Co",
            "Chevron Usa Inc": "Chevron USA Inc",
            "Valero Marketing & Supply Co": "Valero Marketing & Supply",
            "Exxonmobil Oil Corp": "ExxonMobil Oil Corp",
            "Bp Products North America Inc": "BP Products North America",
            "Marathon Petro Sply & Trdg Llc": "Marathon Petro Supply & Trdg",
        }
        buyers_group = VGroup()
        max_b = data.top_importers[0]["share_pct"]
        for idx, b in enumerate(data.top_importers[:6]):
            y_pos = -0.05 - idx * 0.45
            bw = 3.90 * (b["share_pct"] / max_b)
            disp_name = clean_names.get(b["name"], b["name"])
            nm = Text(f"{idx+1}. {disp_name}", font=FONT_SANS, weight=BOLD, font_size=14, color=INK_PRIMARY)
            if nm.width > 4.25:
                nm.scale_to_fit_width(4.25)
            nm.move_to([-4.30, y_pos, 0]).align_to([-6.45, y_pos, 0], LEFT)
            orig = make_badge(b["primary_origin"], AMBER_LIGHT if b["primary_origin"] == "Canada" else TEAL_LIGHT, AMBER if b["primary_origin"] == "Canada" else TEAL, 11)
            orig.move_to([-1.15, y_pos, 0])
            bar = Rectangle(width=bw, height=0.26, fill_color=COBALT, fill_opacity=0.85, stroke_width=0).move_to([-0.20 + bw / 2.0, y_pos, 0])
            pct_t = Text(f"{b['share_pct']:.1f}% ({b['volume']:,.0f} KBbl)", font=FONT_MONO, font_size=13, color=INK_SECONDARY).next_to(bar, RIGHT, buff=0.14)
            buyers_group.add(VGroup(nm, orig, bar, pct_t))

        self.play(LaggedStart(*[FadeIn(bg, shift=LEFT * 0.12) for bg in buyers_group], lag_ratio=0.1), run_time=1.0)


class Scene04_DomesticCirculatory(Slide, MovingCameraScene):
    """Scene 4: Inter-PADD Circulatory System & The West Coast Isolation Gap."""

    def construct(self):
        self.camera.background_color = ManimColor(BG_PAPER)
        data = load_petroflow_data()

        self.add(make_paper_grid(opacity=0.40))
        header = make_header("04 · INTER-PADD LOGISTICS", "The 9.87B Barrel", "Circulatory System", accent_color=COBALT)
        self.play(FadeIn(header, shift=DOWN * 0.12), run_time=0.7)

        # Topological PADD coordinates representing U.S. geography (centered in Beat 1, slides left in Beat 2)
        padd_pos = {
            "PADD 5": np.array([-5.70, 0.35, 0]),
            "PADD 4": np.array([-3.45, 1.38, 0]),
            "PADD 2": np.array([-1.05, 1.38, 0]),
            "PADD 3": np.array([-1.25, -1.25, 0]),
            "PADD 1": np.array([1.25, 0.70, 0]),
        }
        padd_meta = {
            "PADD 5": ("West Coast", PLUM),
            "PADD 4": ("Rockies", TEAL),
            "PADD 2": ("Midwest", COBALT),
            "PADD 3": ("Gulf Coast", AMBER),
            "PADD 1": ("East Coast", CRIMSON),
        }

        nodes = VGroup()
        node_map = {}
        for code, pos in padd_pos.items():
            rname, col = padd_meta[code]
            circ = Circle(radius=0.58 if code in ("PADD 3", "PADD 2") else 0.48, fill_color=BG_CARD, fill_opacity=1.0, stroke_color=col, stroke_width=3.2).move_to(pos)
            t_c = Text(code, font=FONT_SANS, weight=BOLD, font_size=14, color=col).move_to(pos + UP * 0.10)
            t_n = Text(rname, font=FONT_SANS, font_size=11, color=INK_SECONDARY).move_to(pos + DOWN * 0.14)
            grp = VGroup(circ, t_c, t_n)
            nodes.add(grp)
            node_map[code] = grp

        # Flow arteries
        corridors = [
            ("PADD 4", "PADD 2", "1.29B", 4.5, TEAL, False),
            ("PADD 2", "PADD 3", "2.69B\n(54% Crude)", 7.5, COBALT, False),
            ("PADD 3", "PADD 1", "2.64B (98% Refined)", 7.4, AMBER, False),
            ("PADD 3", "PADD 2", "0.99B", 3.5, COBALT_MID, False),
            ("PADD 2", "PADD 1", "0.60B", 2.4, INK_SECONDARY, False),
            ("PADD 3", "PADD 5", "0.19B (Trickle!)", 1.8, CRIMSON, True),
        ]

        arrows = VGroup()
        flow_labels = VGroup()
        pulse_dots = VGroup()
        for orig, dest, lbl_str, sw, col, is_dashed in corridors:
            p1 = padd_pos[orig]
            p2 = padd_pos[dest]
            vec = p2 - p1
            u = vec / np.linalg.norm(vec)
            r1 = 0.62 if orig in ("PADD 3", "PADD 2") else 0.52
            r2 = 0.62 if dest in ("PADD 3", "PADD 2") else 0.52
            # Offset PADD 2 -> PADD 3 (shifts RIGHT) and PADD 3 -> PADD 2 (shifts LEFT) cleanly
            perp = np.array([-u[1], u[0], 0]) * (0.18 if (orig, dest) in [("PADD 2", "PADD 3"), ("PADD 3", "PADD 2")] else 0.0)
            s_pt = p1 + u * r1 + perp
            e_pt = p2 - u * r2 + perp
            if is_dashed:
                line = DashedLine(s_pt, e_pt, stroke_color=col, stroke_width=2.6, dash_length=0.16)
            else:
                line = Arrow(s_pt, e_pt, buff=0.0, stroke_color=col, stroke_width=sw, max_tip_length_to_length_ratio=0.12)
            arrows.add(line)

            mid = (s_pt + e_pt) / 2.0
            offset = UP * 0.24
            if (orig, dest) == ("PADD 2", "PADD 3"):
                # Thick downward arrow sits on RIGHT side -> put compact 2-line label cleanly to its RIGHT
                offset = RIGHT * 0.62 + UP * 0.25
            elif (orig, dest) == ("PADD 3", "PADD 2"):
                # Upward arrow sits on LEFT side -> put label cleanly to its LEFT
                offset = LEFT * 0.48 + DOWN * 0.12
            elif (orig, dest) == ("PADD 3", "PADD 1"):
                offset = RIGHT * 0.88 + DOWN * 0.30
            elif (orig, dest) == ("PADD 2", "PADD 1"):
                offset = UP * 0.28
            elif (orig, dest) == ("PADD 3", "PADD 5"):
                offset = DOWN * 0.32 + LEFT * 0.25

            fl = Text(lbl_str, font=FONT_SANS, weight=BOLD, font_size=12, color=col).move_to(mid + offset)
            flow_labels.add(fl)
            dot = Dot(s_pt, radius=0.06, color=col)
            pulse_dots.add(dot)

        map_group = VGroup(nodes, arrows, flow_labels)
        # Center map horizontally for balanced Beat 1 before sliding left in Beat 2
        beat1_shift = RIGHT * 2.15
        map_group.shift(beat1_shift)
        pulse_dots.shift(beat1_shift)

        self.play(LaggedStart(*[GrowFromCenter(n) for n in nodes], lag_ratio=0.12), run_time=1.0)
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.15), LaggedStart(*[FadeIn(fl) for fl in flow_labels], lag_ratio=0.15), run_time=1.5)
        # Animate flow pulses along arteries!
        self.play(
            *[MoveAlongPath(pulse_dots[i], Line(arrows[i].get_start(), arrows[i].get_end()), rate_func=smooth) for i in range(len(arrows))],
            run_time=1.3,
        )
        self.play(FadeOut(pulse_dots), run_time=0.3)

        self.next_slide(
            notes=(
                "Nearly 9.87 billion barrels move domestically between PADD districts. Notice the great "
                "circulatory loop: PADD 4 feeds PADD 2, PADD 2 sends 2.69B Bbl south into Gulf Coast PADD 3, "
                "and PADD 3 pumps 2.64B Bbl of refined fuels east to PADD 1. Meanwhile, West Coast PADD 5 "
                "gets almost nothing — an isolated energy island."
            )
        )

        # Beat 2: Slide map cleanly to left & reveal right-side Transport Mode Split + Net Flow Equation
        panel = make_card(width=4.35, height=4.95, fill_color=BG_CARD, border_color=BORDER_SUBTLE).move_to(RIGHT * 4.275 + DOWN * 0.05)
        p_head = Text("Transport Mode Backbone", font=FONT_SANS, weight=BOLD, font_size=16, color=INK_PRIMARY).move_to(panel[-1].get_top() + DOWN * 0.38)

        modes = [
            ("Pipeline", data.mode_shares["Pipeline"]["share_pct"], COBALT),
            ("Rail", data.mode_shares["Rail"]["share_pct"], AMBER),
            ("Tanker & Barge", data.mode_shares["Tanker & Barge"]["share_pct"], TEAL),
        ]
        m_bars = VGroup()
        for i, (mname, mpct, mcol) in enumerate(modes):
            y_p = 1.45 - i * 0.62
            t_m = Text(f"{mname}: {mpct:.1f}%", font=FONT_SANS, weight=BOLD, font_size=13, color=INK_PRIMARY).move_to([3.20, y_p + 0.16, 0]).align_to([2.45, y_p, 0], LEFT)
            bg_b = Rectangle(width=3.65, height=0.20, fill_color=BG_ALT, fill_opacity=1.0, stroke_width=0).move_to([4.275, y_p - 0.10, 0])
            fg_b = Rectangle(width=3.65 * mpct / 100.0, height=0.20, fill_color=mcol, fill_opacity=0.90, stroke_width=0).align_to(bg_b, LEFT).set_y(y_p - 0.10)
            m_bars.add(VGroup(t_m, bg_b, fg_b))

        net_eq = tex_math(r"\textcolor{ink}{\mathrm{Net}_k} = \textcolor{teal}{\mathrm{In}_k} - \textcolor{crimson}{\mathrm{Out}_k}", font_size=28).move_to([4.275, -0.35, 0])

        net_rows = VGroup()
        order = ["PADD 1", "PADD 5", "PADD 4", "PADD 3", "PADD 2"]
        for pcode in order:
            nv = data.padd_net_flows[pcode]["net_total"] / 1e6
            col = TEAL if nv > 0 else CRIMSON
            row_t = Text(f"{pcode}: {nv:+.2f}B Bbl", font=FONT_MONO, weight=BOLD, font_size=13, color=col)
            net_rows.add(row_t)
        net_rows.arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([4.275, -1.55, 0])

        self.play(map_group.animate.shift(-beat1_shift), FadeIn(panel), Write(p_head), LaggedStart(*[FadeIn(mb, shift=LEFT * 0.1) for mb in m_bars], lag_ratio=0.15), run_time=1.0)
        self.play(animate_math(net_eq), LaggedStart(*[FadeIn(nr, shift=UP * 0.08) for nr in net_rows], lag_ratio=0.1), run_time=1.0)
        self.wait(0.15)

        self.next_slide(
            notes=(
                "Pipelines carry 82.3% of all domestic volume. Computing Net Flow = Inflows minus Outflows "
                "shows PADD 1 (+2.83B) and PADD 5 (+0.47B) are net receivers, while PADD 2, 3, and 4 act as "
                "net redistributors."
            )
        )

        # Beat 3: Zoom focus on the PADD 3 -> PADD 5 Isolation Gap!
        self.camera.frame.save_state()
        iso_callout = make_callout(
            "The West Coast Isolation Gap:",
            "PADD 3 → PADD 5 moves just 186M Bbl over 2 years (almost zero crude) — setting up California's fuel premium.",
            accent=CRIMSON,
        ).to_edge(DOWN, buff=0.22)
        self.play(
            Circumscribe(arrows[-1], color=CRIMSON, buff=0.15),
            Indicate(flow_labels[-1], color=CRIMSON),
            FadeIn(iso_callout, shift=UP * 0.15),
            run_time=1.0,
        )
        self.wait(0.20)
