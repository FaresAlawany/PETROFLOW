# U.S. Petroleum Supply Chain Intelligence (2024–2025)
## 3Blue1Brown-Style Light-Mode Manim Slides Presentation Plan

## Overview
- **Topic**: Structural Anatomy, Concentration Risk, Domestic Logistics, Refining Bottlenecks, and Price Mechanics of the U.S. Petroleum Supply Chain (Jan 2024 – Dec 2025).
- **Hook**: The U.S. imports **6.08 Billion Barrels** from **82 nations** — an illusion of global diversification. Yet **one single neighbor supplies 55.3%**, two interior U.S. districts depend **100% on that neighbor**, and the **Gulf Coast refines 54.3% of the nation's fuel while importing only 13.7% of its crude**.
- **Target Audience**: Executive energy stakeholders, data & BI architects, supply chain analysts.
- **Estimated Length**: ~12–15 minutes interactive presentation across **8 Scenes** (~28 interactive slide steps with speaker notes).
- **Key Insight ("Aha Moment")**: National averages conceal severe **regional asymmetries**. Squaring market shares ($\mathrm{HHI} = \sum s_i^2$) reveals Canada alone creates **96.2%** of national concentration risk ($55.33^2 = 3{,}061$ of $3{,}183$). Simultaneously, tightening refinery capacity ($-434\text{ KBbl/d}$ combined in PADD 3 & 5) pushed utilization to **94.8%**, causing 3-2-1 crack spreads to **expand +22.2%** in 2025 even as crude prices fell $10/BBL — while physical pipeline isolation inflicted an **$11.21/BBL West Coast fuel premium**.

## Narrative Arc
1. **Curiosity (Scene 1)**: Open with the visual paradox of 82 suppliers vs. extreme regional fragility.
2. **Trust & Foundation (Scene 2)**: Show the 6-fact / 4-dimension Galaxy Schema and the raw-to-clean EIA audit (proving the thesis holds even under duplicate-record sensitivity).
3. **Mathematical Revelation (Scenes 3–4)**: Prove concentration risk geometrically by squaring shares ($s_i^2$), then trace the 9.87B-barrel domestic circulatory system connecting PADDs 1–5.
4. **Physical & Economic Mechanism (Scenes 5–6)**: Link refinery utilization bottlenecks (97.3% peak in PADD 3) to the 3-2-1 crack spread inversion and LA's isolation premium.
5. **Stress Test & Synthesis (Scenes 7–8)**: Run a live animated supply-shock slider ($0\% \to 50\% \to 100\%$) showing where the grid breaks, and synthesize four strategic imperatives.

---

## Color Palette (Light-Paper 3Blue1Brown Editorial Theme)
- **Background**: `#F8F6F0` (Warm Ivory Paper — zero dark canvas)
- **Elevated Card Surface**: `#FFFFFF` with hairline `#DFD9CC` border
- **Subtle Coordinate Grid**: `#E9E3D5`
- **Primary Ink**: `#182433` (Deep Slate Navy)
- **Secondary Ink**: `#526478` (Muted Steel Slate)
- **Primary Accent (Cobalt Blue — Crude / Pipelines / PADD Core)**: `#1D5B9E` (fill tint `#D6E6F7`)
- **Highlight Gold (Burnished Amber — Refined Fuel / Crack Spread / Key Insight)**: `#C87800` (fill tint `#FBEBD0`)
- **Teal Emerald (Non-OPEC / Retained Supply / Positive Growth)**: `#0E7C6B` (fill tint `#D5EFEA`)
- **Crimson Coral (Risk / Shortfall / High HHI / Peak Utilization)**: `#C0392B` (fill tint `#FADBD8`)
- **Indigo Plum (OPEC / West Coast Isolation / Secondary Contrast)**: `#6B4C9A` (fill tint `#E8E0F5`)

---

## Scene 1: `Scene01_IntroParadox` — The Diversification Illusion
- **Slides / Beats**: 3 interactive beats
- **Visual Elements**:
  - Subtle coordinate plane grid fading in on warm ivory paper.
  - Stylized 5-node PADD network & radiating 82-country import rays.
  - Dual header logos (`logo_chapter.png` & `logo_event.png`) + Title + 2×2 Project Team grid + 4 animated KPI counters (`6.08B Bbl`, `44,210 Shipments`, `82 Nations`, `$74.81 Brent`).
  - Central Paradox Callout questioning why 82 partners behave like a fragile monopoly.
- **Transitions**: Morphs emblem nodes into the 4-hub / 6-fact schema skeleton or clears cleanly with title continuity.

## Scene 2: `Scene02_GalaxyAndAudit` — Galaxy Schema & Data Integrity Audit
- **Slides / Beats**: 3 interactive beats
- **Visual Elements**:
  - Animated **Galaxy Schema (Fact Constellation)**: 4 conformed dimensions (`Dim_Date`, `Dim_Regions`, `Dim_Countries`, `Dim_Products`) linked via glowing cobalt/amber Bezier conduits to 6 fact tables.
  - **EIA Cleaning Ledger** (`Meta_README` audit): `"Gulf Coasst"` (45 rows), `"South Korea" / "The Bahamas"` (1,158 rows $\to$ 100% bloc match), unit reconciliation ($\text{KBbl/mo} = \text{KBbl/d} \times \text{Days}$).
  - **Duplicate Sensitivity Proof**: Side-by-side animated bar comparison (`All 44,210 rows: 6.08B Bbl, HHI 3,183` vs. `Excl. 10,061 Possible Duplicates: 5.49B Bbl, HHI 2,813`) showing both exceed the 2,500 threshold.

## Scene 3: `Scene03_ConcentrationHHI` — The Quadratic Geometry of Concentration
- **Slides / Beats**: 4 interactive beats
- **Visual Elements**:
  - Display LaTeX formula: $\mathrm{HHI} = \sum_{i=1}^{82} s_i^2$.
  - **3b1b Geometric Area Proof**: Horizontal unit strip ($0$ to $100\%$) partitioned by top suppliers, then each segment smoothly expands downward into a literal $s_i \times s_i$ square!
  - Canada's $55.33\%^2 = 3{,}061$ cobalt square visually towers over the remaining 81 nations' tiny $122$ cluster, crossing the dashed `2,500 High-Concentration Threshold`.
  - **2024 $\to$ 2025 Shift + Corporate Buyers**: Animated delta bars showing imports $-6.2\%$ while HHI climbs $3{,}108 \to 3{,}266$; highlights top buyers (`Phillips 66` 11.9%, `Chevron` 7.8%, `Valero` 7.3%) and `Korea, South` (100% refined product!).

## Scene 4: `Scene04_DomesticCirculatory` — The 9.87 Billion Barrel Circulatory System
- **Slides / Beats**: 4 interactive beats
- **Visual Elements**:
  - Stylized topological PADD 1–5 U.S. map diagram positioned geographically (PADD 5 West, PADD 4 Rockies, PADD 2 Midwest, PADD 3 Gulf Coast, PADD 1 East Coast).
  - Animated flow pulses moving along scaled corridors:
    - `PADD 4 → PADD 2` (`1.29B Bbl`)
    - `PADD 2 → PADD 3` (`2.69B Bbl`, 54% crude)
    - `PADD 3 → PADD 1` (`2.64B Bbl`, 98% refined products)
    - Thin dashed trickle `PADD 3 → PADD 5` (`0.19B Bbl`) highlighting West Coast isolation!
  - Modal split bar (`Pipeline 82.3%`, `Rail 9.3%`, `Tanker & Barge 8.4%`) and Net Balance equation $\mathrm{Net}_k = \mathrm{In}_k - \mathrm{Out}_k$ (`PADD 1 +2.83B`, `PADD 5 +0.47B`, `PADD 2 -1.41B`, `PADD 3 -0.95B`, `PADD 4 -0.94B`).

## Scene 5: `Scene05_RefiningBottleneck` — Capacity Contraction & The Utilization Squeeze
- **Slides / Beats**: 4 interactive beats
- **Visual Elements**:
  - 5 PADD Refinery Tank Meters showing `Operable Capacity` vs `Crude Inputs` (`18,266 KBbl/d` national capacity, `9,917 KBbl/d` in PADD 3 = 54.3%).
  - **Q2 2025 Stress Gauge**: PADD 3 surges to `97.3%` utilization as capacity contracts (`-264 KBbl/d` in PADD 3, `-170 KBbl/d` in PADD 5 across 2024–2025).
  - Animated quarterly utilization trajectory (`2024 Q1: 85.8%` $\to$ `2025 Q3: 94.8%`) approaching the `95% Saturation Ceiling`.
  - **Refinery Output Slate Transformation**: 14.24B Bbl fuel bar splitting into Gasoline (`49.0%` $\approx 2$ parts), Diesel (`25.5%` $\approx 1$ part), Jet Fuel (`9.3%`), etc. — naturally deriving the **3-2-1 ratio**!

## Scene 6: `Scene06_PricesAndCrackSpread` — Crude Drops, Margins Expand & The LA Premium
- **Slides / Beats**: 4 interactive beats
- **Visual Elements**:
  - Dual-panel 24-month `Axes` (`Jan 2024 – Dec 2025`):
    1. Top/Left Curve: **Brent Crude** (`$74.81` avg), **OPEC Landed Cost** (`$73.45`), and **Non-OPEC Landed Cost** (`$66.22`), with shaded `$7.23/BBL` OPEC-vs-Non-OPEC spread + country cost dots (`Canada $63.72` vs `Nigeria $81.52`).
    2. **The 2025 Inversion**: Smoothly animate LaTeX $\mathrm{Crack}_{3\text{-}2\text{-}1} = \frac{2P_{\text{Gas}} + P_{\text{Diesel}}}{3} - P_{\text{Brent}}$ and trace the Gulf 3-2-1 Crack Spread climbing **+22.2%** (`$15.19` in 2024 $\to$ `$18.57` in 2025, `$23.67` peak) while WTI drops `-$11.09/BBL`!
    3. **Regional Isolation Tax**: Bar & correlation comparison (`LA Gas $100.55, r=0.592` vs `NY $91.15` vs `Gulf $89.34, r=0.874`), proving the `$11.21/BBL` pipeline-isolation spread.

## Scene 7: `Scene07_SupplyShockSimulator` — Live Stress Test: Where the Grid Breaks
- **Slides / Beats**: 3 interactive beats
- **Visual Elements**:
  - Dynamic `ValueTracker` Shock Slider (`0% → 25% → 50% → 100%` cut to **Canada**) driving real-time updates across:
    - Formula: $\mathrm{Shortfall} = V_{\text{target}} \times \alpha_{\text{shock}}$
    - National Supply Retention Bar (`6.08B → 5.24B → 4.40B → 2.72B Bbl`)
    - Regional Vulnerability Bars showing **PADD 2 (`100%` Canada)** and **PADD 4 (`100%` Canada)** collapsing linearly while **PADD 3 (`12.6%` Canada)** stays insulated.
  - Contingency Pool Reality Check: Comparing the `1.68B Bbl` 50%-Canada gap against full 2-year volumes of Mexico (`413M Bbl`), Saudi Arabia (`243M Bbl`), Brazil (`192M Bbl`), and Iraq (`187M Bbl`) — proving maritime suppliers cannot physically replace landlocked pipeline feeds into PADDs 2 & 4.

## Scene 8: `Scene08_Synthesis` — Four Strategic Pillars & Closing
- **Slides / Beats**: 3 interactive beats
- **Visual Elements**:
  - Unified 2×2 Light-Paper Synthesis Grid tying all four mathematical/physical findings together (`Asymmetric Concentration`, `Circulatory Leverage`, `Refining Squeeze`, `Regional Resilience`).
  - Final call-to-action summary linking the interactive EIA analytics model with reproducible quantitative audit.
  - Closing attribution card (`U.S. Petroleum Supply Chain Intelligence | 2024–2025 | EIA Data`) with 2×2 Project Team grid and dual-logo badges.

---

## Mathematical Content (Rendered via Tectonic LaTeX → Vector SVG)
1. $\mathrm{HHI} = \sum_{i=1}^{N} s_i^2$
2. $\mathrm{CR}_5 = \sum_{i=1}^{5} s_{(i)} = 72.4\%$
3. $C_{\text{month}} = C_{\text{day}} \times D_{\text{month}}$
4. $\mathrm{Import\ Dep.}_k = \frac{\mathrm{Crude\ Imports}_k}{\mathrm{Refinery\ Inputs}_k}$
5. $\mathrm{Net\ Flow}_k = \mathrm{In}_k - \mathrm{Out}_k$
6. $\mathrm{Utilization}_k = \frac{\mathrm{Crude\ Inputs}_k}{\mathrm{Operable\ Capacity}_k}$
7. $\mathrm{Crack}_{3\text{-}2\text{-}1} = \frac{2\,P_{\text{Gas}} + P_{\text{Diesel}}}{3} - P_{\text{Brent}}$
8. $\Delta V_{\text{shortfall}} = V_{\text{target}} \times \alpha_{\text{shock}}$

## Implementation Order
1. `presentation/data_loader.py` (compute & verify every metric from `Clean Data/Clean_Data.xlsx`)
2. `presentation/theme_3b1b.py` (light palette, Tectonic LaTeX→SVG cached renderer, reusable cards/headers/progress chrome)
3. `presentation/scenes_part1.py` (Scenes 1–4)
4. `presentation/scenes_part2.py` (Scenes 5–8)
5. `presentation/deck.py` (entry point exposing all 8 `Slide` classes in sequence)
6. `presentation/reveal_light.html` (custom light-paper Reveal.js template)
7. `presentation/build_pptx.py` & `presentation/build_video.py` (1080p60 PowerPoint and combined MP4 video exporters)
