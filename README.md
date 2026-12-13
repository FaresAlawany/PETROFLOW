# PETROFLOW — U.S. Petroleum Intelligence Platform (2024–2025)

**Turning complex petroleum supply chain data into actionable business intelligence.**

PETROFLOW is an interactive Power BI analytics platform designed to analyze the U.S. petroleum supply chain throughout 2024 and 2025.

The project integrates international imports, domestic petroleum movements, regional refining operations, and market prices into a unified analytical environment to explore supply dependencies, operational performance, and potential disruption risks.

## Project Overview

The U.S. petroleum supply chain is a complex network connecting international suppliers, domestic transportation systems, regional refineries, and energy markets.

PETROFLOW transforms these interconnected datasets into business insights through interactive dashboards and scenario-based analysis.

**Reporting Period:** January 2024 – December 2025  
**Geographic Scope:** U.S. PADD 1–5 and international supplier countries  
**Data Source:** U.S. Energy Information Administration (EIA)

---

## Dashboard Modules

The platform consists of a landing page and seven analytical modules.

| Module | Business Questions |
|---|---|
| Executive Overview | What is the overall state of U.S. petroleum imports and regional supply? |
| Global Supply Sources | Who supplies U.S. petroleum, and how concentrated is import dependency? |
| Inter-PADD Logistics | How does petroleum move between U.S. regions, and which transportation modes dominate? |
| Refining Capacity & Utilization | Where is refining capacity located, and how efficiently is it being used? |
| Supply Shock Simulator | What could happen if imports from a selected supplier were reduced? |
| Prices & Economics | How do crude benchmarks, landed costs, and regional fuel prices compare? |
| Methodology & Data Dictionary | How are the results calculated, and what assumptions support the analysis? |

---

## Dashboard Preview

### Landing Page
![PETROFLOW Landing Page](Photos/Landing_Page.png)

### Executive Overview
![Executive Overview](Photos/Overview.png)

### Global Supply Sources
![Global Supply Sources](Photos/Supply.png)

### Inter-PADD Logistics
![Inter-PADD Logistics](Photos/Logistics.png)

### Refining Capacity & Utilization
![Refining Operations](Photos/Refining.png)

### Supply Shock Simulator
![Supply Shock Simulator](Photos/Risk%20Simulator.png)

### Prices & Economics
![Prices & Economics](Photos/Prices.png)

### Methodology
![Methodology](Photos/Method.png)

---

## Key Features

### Global Supply Analysis
- Supplier country rankings.
- OPEC vs. Non-OPEC comparisons.
- Import dependency and supplier concentration.
- Market concentration analysis using HHI.

### Domestic Logistics
- Petroleum movements between PADD regions.
- Crude oil vs. refined product movements.
- Transportation mode analysis.
- Regional movement corridors.

### Refining Operations
- Operable refining capacity.
- Refinery crude inputs.
- Refinery utilization and idle capacity.
- Production analysis across major petroleum products.

### Interactive Supply Shock Simulator

A What-If scenario analysis tool that allows users to simulate hypothetical reductions in imports from selected suppliers.

It estimates:
- Potential import shortfall.
- Post-shock supply.
- National supply exposure.
- The impact of different disruption scenarios.

*The simulator represents hypothetical scenarios, not actual recorded supply disruptions.*

### Prices & Economics
- Brent crude benchmark analysis.
- Country-level landed cost comparisons.
- OPEC vs. Non-OPEC landed cost spread.
- Regional gasoline and diesel prices.
- Indicative Gulf Coast 3-2-1 crack spread.

---

## Data Model & Architecture

PETROFLOW uses a **Galaxy Schema (Fact Constellation)** architecture consisting of six fact tables and four shared dimension tables.

### Fact Tables

| Table | Description |
|---|---|
| `Fact_Imports` | International petroleum import records. |
| `Fact_Domestic_Movements` | Domestic petroleum movements between PADD regions. |
| `Fact_Regional_Refining` | Regional refinery capacity, utilization, and production. |
| `Fact_PADD_Monthly` | Monthly regional petroleum supply balance. |
| `Fact_Monthly_Prices` | Monthly crude and petroleum product prices. |
| `Fact_Country_Prices` | Country-level landed costs. |

### Dimension Tables

| Table | Description |
|---|---|
| `Dim_Date` | Calendar and reporting attributes. |
| `Dim_Regions` | PADD regions and geographic attributes. |
| `Dim_Countries` | Supplier countries and market classifications. |
| `Dim_Products` | Petroleum product classifications. |

Shared dimensions provide consistent filtering across the analytical model while avoiding direct fact-to-fact relationships.

---

## Technology Stack

- **Microsoft Power BI:** Interactive dashboards and data visualization.
- **Power Query:** Data preparation and transformation.
- **DAX:** Business metrics and analytical calculations.
- **Data Modeling:** Galaxy Schema architecture.
- **What-If Parameters:** Interactive scenario simulation.

---

## Selected Project Metrics

| Metric | Result |
|---|---:|
| Total Petroleum Imports | 6,080,726 KBbl |
| Average Brent Crude Price | $74.81 / BBL |
| Average Country Landed Cost | $69.25 / BBL |
| Average Gulf Gasoline Price | $89.34 / BBL |
| Average Gulf Diesel Price | $96.40 / BBL |
| Gulf 3-2-1 Crack Spread | $16.88 / BBL |
| OPEC vs. Non-OPEC Landed Cost Spread | $7.23 / BBL |
| Market HHI Risk Score | 3,183 |

*Values represent project-level aggregates for the reporting period and may vary according to dashboard filters.*

---

## Repository Structure

```text
PETROFLOW/
│
├── Clean Data/
│   └── Clean_Data.xlsx
│
├── Dashboard/
│   └── Dashboard.pbix
│
├── Photos/
│   ├── Landing_Page.png
│   ├── Overview.png
│   ├── Supply.png
│   ├── Logistics.png
│   ├── Refining.png
│   ├── Risk Simulator.png
│   ├── Prices.png
│   └── Method.png
│
├── Row Data/
│   └── US_Energy_Dataset_2024_2025.xlsx
│
└── README.md
```

---

## Methodology & Limitations

- Import quantities are expressed in thousand barrels (KBbl).
- Price indicators are expressed in USD per barrel.
- Supplier concentration is evaluated using the Herfindahl-Hirschman Index (HHI).
- Supply shock calculations are hypothetical and depend on selected supplier volumes.
- The 3-2-1 crack spread is an indicative gross refining spread, not actual refinery net profit.
- Historical data covers 2024–2025 and does not represent real-time market monitoring.

---

## Project Objective

PETROFLOW demonstrates how business intelligence can connect different parts of a complex energy supply chain into one analytical platform.

Rather than focusing solely on visualization, the project emphasizes data modeling, analytical calculations, business questions, and scenario-based decision support.

## Author

**Fares Mohamed**

- GitHub: [FaresAlawany](https://github.com/FaresAlawany)
- LinkedIn: [Fares Mohamed](https://www.linkedin.com/in/faresalawany/)

---

**PETROFLOW — Turning Petroleum Data into Intelligence.**
