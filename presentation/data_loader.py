"""Verified analytical data loader for the PETROFLOW presentation.

Computes all summary statistics, time series, network flows, refining balances,
price spreads, and supply-shock counterfactuals directly from Clean_Data.xlsx
so every number shown in Manim Slides is 100% grounded in the repository data.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
CLEAN_XLSX = REPO_ROOT / "Clean Data" / "Clean_Data.xlsx"


@dataclass(frozen=True)
class PetroflowData:
    # Core import totals
    total_imports_kbbl: float
    total_shipments: int
    total_countries: int
    avg_monthly_imports_kbbl: float
    imports_2024_kbbl: float
    imports_2025_kbbl: float
    imports_yoy_pct: float
    crude_imports_kbbl: float
    refined_imports_kbbl: float
    crude_share_pct: float

    # HHI & Concentration
    hhi_all: float
    hhi_2024: float
    hhi_2025: float
    cr1_canada_pct: float
    cr1_canada_2024_pct: float
    cr1_canada_2025_pct: float
    cr5_pct: float
    canada_hhi_contrib: float
    rest_hhi_contrib: float

    # DQ Audit & sensitivity
    dq_gulf_typo_rows: int
    dq_country_std_rows: int
    dq_missing_qty_rows: int
    dq_zero_qty_rows: int
    dq_possible_dup_rows: int
    nodup_imports_kbbl: float
    nodup_hhi: float
    nodup_canada_pct: float

    # Tables / series for charts
    top_countries: list[dict[str, Any]]
    top_importers: list[dict[str, Any]]
    padd_imports: dict[str, dict[str, float]]
    monthly_series: pd.DataFrame

    # Domestic movements
    total_domestic_kbbl: float
    domestic_2024_kbbl: float
    domestic_2025_kbbl: float
    mode_shares: dict[str, dict[str, float]]
    top_corridors: list[dict[str, Any]]
    padd_net_flows: dict[str, dict[str, float]]

    # Refining
    avg_capacity_kbbl_d: float
    avg_inputs_kbbl_d: float
    avg_utilization_pct: float
    total_fuel_prod_kbbl: float
    padd_refining: dict[str, dict[str, float]]
    quarterly_refining: pd.DataFrame
    yield_shares: list[dict[str, Any]]

    # Prices & Spreads
    avg_wti: float
    avg_brent: float
    avg_opec_landed: float
    avg_non_opec_landed: float
    opec_spread: float
    avg_gulf_gas: float
    avg_ny_gas: float
    avg_la_gas: float
    avg_gulf_diesel: float
    avg_la_diesel: float
    avg_crack_321: float
    crack_2024: float
    crack_2025: float
    crack_peak: float
    wti_2024: float
    wti_2025: float
    la_gulf_gas_spread: float
    corr_gulf_gas_wti: float
    corr_la_gas_wti: float
    country_landed_costs: list[dict[str, Any]]

    # Risk shock baseline
    canada_total_kbbl: float
    mexico_total_kbbl: float
    saudi_total_kbbl: float
    brazil_total_kbbl: float
    iraq_total_kbbl: float
    opec_total_kbbl: float


@lru_cache(maxsize=1)
def load_petroflow_data() -> PetroflowData:
    xl = pd.ExcelFile(CLEAN_XLSX)
    imp = pd.read_excel(xl, "Fact_Imports")
    padd_m = pd.read_excel(xl, "Fact_PADD_Monthly")
    ref = pd.read_excel(xl, "Fact_Regional_Refining")
    mov = pd.read_excel(xl, "Fact_Domestic_Movements")
    pm = pd.read_excel(xl, "Fact_Monthly_Prices")
    pc = pd.read_excel(xl, "Fact_Country_Prices")
    dd = pd.read_excel(xl, "Dim_Date")

    imp_y = imp.merge(dd[["Report_Month", "Year", "Quarter", "Month_Num"]], on="Report_Month", how="left")

    total_imp = float(imp["Quantity_Thousand_Barrels"].sum())
    imp_2024 = float(imp_y.loc[imp_y["Year"] == 2024, "Quantity_Thousand_Barrels"].sum())
    imp_2025 = float(imp_y.loc[imp_y["Year"] == 2025, "Quantity_Thousand_Barrels"].sum())
    crude_imp = float(imp.loc[imp["Is_Crude"] == "Yes", "Quantity_Thousand_Barrels"].sum())
    refined_imp = float(imp.loc[imp["Is_Crude"] == "No", "Quantity_Thousand_Barrels"].sum())

    # HHI helper
    def _hhi_stats(df_sub: pd.DataFrame) -> tuple[float, float, float]:
        s = df_sub.groupby("Supplier_Country")["Quantity_Thousand_Barrels"].sum()
        pct = 100.0 * s / s.sum()
        return float((pct ** 2).sum()), float(pct.get("Canada", 0.0)), float(pct.nlargest(5).sum())

    hhi_all, cr1_can, cr5 = _hhi_stats(imp)
    hhi_24, cr1_24, _ = _hhi_stats(imp_y[imp_y["Year"] == 2024])
    hhi_25, cr1_25, _ = _hhi_stats(imp_y[imp_y["Year"] == 2025])
    can_contrib = cr1_can ** 2

    # DQ counts
    dq_str = imp["DQ_Flag"].fillna("")
    dq_gulf = int(dq_str.str.contains("Region typo fixed").sum())
    dq_ctry = int(dq_str.str.contains("Country name standardised").sum())
    dq_miss = int(dq_str.str.contains("Quantity missing").sum())
    dq_zero = int(dq_str.str.contains("Quantity zero").sum())
    dq_dup = int(dq_str.str.contains("Possible duplicate").sum())

    imp_nodup = imp[~dq_str.str.contains("Possible duplicate")]
    nodup_vol = float(imp_nodup["Quantity_Thousand_Barrels"].sum())
    hhi_nd, can_nd, _ = _hhi_stats(imp_nodup)

    # Top countries with YoY
    cy = imp_y.pivot_table(
        index="Supplier_Country",
        columns="Year",
        values="Quantity_Thousand_Barrels",
        aggfunc="sum",
        fill_value=0.0,
    )
    cy["Total"] = cy[2024] + cy[2025]
    cy["Share"] = 100.0 * cy["Total"] / total_imp
    cy["YoY"] = 100.0 * (cy[2025] - cy[2024]) / cy[2024].replace(0.0, np.nan)
    crude_by_c = imp[imp["Is_Crude"] == "Yes"].groupby("Supplier_Country")["Quantity_Thousand_Barrels"].sum()
    cy["Crude_Pct"] = 100.0 * crude_by_c.reindex(cy.index, fill_value=0.0) / cy["Total"]
    top_countries = [
        {
            "country": idx,
            "v2024": float(row[2024]),
            "v2025": float(row[2025]),
            "total": float(row["Total"]),
            "share_pct": float(row["Share"]),
            "yoy_pct": float(row["YoY"]) if pd.notna(row["YoY"]) else 0.0,
            "crude_pct": float(row["Crude_Pct"]),
        }
        for idx, row in cy.sort_values("Total", ascending=False).head(12).iterrows()
    ]

    # Top importers
    imp_tot = imp.groupby("Importer_Name")["Quantity_Thousand_Barrels"].sum().sort_values(ascending=False).head(8)
    imp_prim = imp.groupby(["Importer_Name", "Supplier_Country"])["Quantity_Thousand_Barrels"].sum().reset_index()
    top_importers = []
    for name, vol in imp_tot.items():
        prim = imp_prim[imp_prim["Importer_Name"] == name].sort_values("Quantity_Thousand_Barrels", ascending=False).iloc[0]
        top_importers.append(
            {
                "name": name,
                "volume": float(vol),
                "share_pct": float(100.0 * vol / total_imp),
                "primary_origin": str(prim["Supplier_Country"]),
            }
        )

    # PADD imports & Canada dependency
    padd_imports: dict[str, dict[str, float]] = {}
    for padd, grp in imp.groupby("PADD_Code"):
        tot = float(grp["Quantity_Thousand_Barrels"].sum())
        can = float(grp.loc[grp["Supplier_Country"] == "Canada", "Quantity_Thousand_Barrels"].sum())
        crd = float(grp.loc[grp["Is_Crude"] == "Yes", "Quantity_Thousand_Barrels"].sum())
        padd_imports[str(padd)] = {
            "total": tot,
            "share_pct": 100.0 * tot / total_imp,
            "canada_vol": can,
            "canada_pct": 100.0 * can / tot if tot else 0.0,
            "crude_pct": 100.0 * crd / tot if tot else 0.0,
        }

    # Monthly series merged with prices
    m_tot = imp.groupby("Report_Month")["Quantity_Thousand_Barrels"].sum().rename("Imports_KBbl")
    m_can = imp[imp["Supplier_Country"] == "Canada"].groupby("Report_Month")["Quantity_Thousand_Barrels"].sum().rename("Canada_KBbl")
    pm_c = pm.copy()
    pm_c["Crack_321"] = ((2.0 * pm_c["Gulf_Gasoline_USD_per_BBL"] + pm_c["Gulf_Diesel_USD_per_BBL"]) / 3.0) - pm_c["Brent_Crude_USD_per_BBL"]
    monthly_df = (
        pd.concat([m_tot, m_can], axis=1)
        .reset_index()
        .merge(pm_c, on="Report_Month")
        .merge(dd[["Report_Month", "Year", "Quarter", "Month_Num"]], on="Report_Month")
        .sort_values("Report_Month")
        .reset_index(drop=True)
    )
    monthly_df["Imports_3M_MA"] = monthly_df["Imports_KBbl"].rolling(3, min_periods=1).mean()

    # Domestic movements
    mov_y = mov.merge(dd[["Report_Month", "Year"]], on="Report_Month")
    tot_dom = float(mov["Total_Moved_kbbl"].sum())
    dom_24 = float(mov_y.loc[mov_y["Year"] == 2024, "Total_Moved_kbbl"].sum())
    dom_25 = float(mov_y.loc[mov_y["Year"] == 2025, "Total_Moved_kbbl"].sum())

    mode_shares: dict[str, dict[str, float]] = {}
    for m, r in mov.groupby("Transport_Mode")[["Crude_Oil_Moved_kbbl", "Refined_Products_Moved_kbbl", "Total_Moved_kbbl"]].sum().iterrows():
        mode_shares[str(m)] = {
            "crude": float(r["Crude_Oil_Moved_kbbl"]),
            "refined": float(r["Refined_Products_Moved_kbbl"]),
            "total": float(r["Total_Moved_kbbl"]),
            "share_pct": float(100.0 * r["Total_Moved_kbbl"] / tot_dom),
        }

    cor_df = mov.groupby("Route_Code")[["Crude_Oil_Moved_kbbl", "Refined_Products_Moved_kbbl", "Total_Moved_kbbl"]].sum().sort_values("Total_Moved_kbbl", ascending=False)
    top_corridors = [
        {
            "route": str(idx),
            "crude": float(r["Crude_Oil_Moved_kbbl"]),
            "refined": float(r["Refined_Products_Moved_kbbl"]),
            "total": float(r["Total_Moved_kbbl"]),
            "share_pct": float(100.0 * r["Total_Moved_kbbl"] / tot_dom),
            "crude_pct": float(100.0 * r["Crude_Oil_Moved_kbbl"] / r["Total_Moved_kbbl"]),
        }
        for idx, r in cor_df.head(10).iterrows()
    ]

    inflow = mov.groupby("Dest_PADD")[["Crude_Oil_Moved_kbbl", "Refined_Products_Moved_kbbl", "Total_Moved_kbbl"]].sum()
    outflow = mov.groupby("Origin_PADD")[["Crude_Oil_Moved_kbbl", "Refined_Products_Moved_kbbl", "Total_Moved_kbbl"]].sum()
    padd_net: dict[str, dict[str, float]] = {}
    for padd in ["PADD 1", "PADD 2", "PADD 3", "PADD 4", "PADD 5"]:
        inf_t = float(inflow.loc[padd, "Total_Moved_kbbl"]) if padd in inflow.index else 0.0
        out_t = float(outflow.loc[padd, "Total_Moved_kbbl"]) if padd in outflow.index else 0.0
        inf_c = float(inflow.loc[padd, "Crude_Oil_Moved_kbbl"]) if padd in inflow.index else 0.0
        out_c = float(outflow.loc[padd, "Crude_Oil_Moved_kbbl"]) if padd in outflow.index else 0.0
        padd_net[padd] = {
            "in_total": inf_t,
            "out_total": out_t,
            "net_total": inf_t - out_t,
            "net_crude": inf_c - out_c,
        }

    # Refining
    ref_m = ref.groupby("Report_Month")[["Operable_Capacity_kbbl_per_Day", "Refinery_Crude_Inputs_kbbl_per_Day"]].sum()
    avg_cap = float(ref_m["Operable_Capacity_kbbl_per_Day"].mean())
    avg_inp = float(ref_m["Refinery_Crude_Inputs_kbbl_per_Day"].mean())
    avg_util = 100.0 * avg_inp / avg_cap
    tot_fuel = float(ref["Total_Fuel_Production_kbbl"].sum())

    pm_agg = padd_m.groupby("PADD_Code").agg(
        Crude_Imp=("Crude_Imports_kbbl", "sum"),
        Crude_Inputs_Mo=("Crude_Inputs_Month_kbbl", "sum"),
    )
    padd_ref: dict[str, dict[str, float]] = {}
    for padd, grp in ref.groupby("PADD_Code"):
        c = float(grp["Operable_Capacity_kbbl_per_Day"].mean())
        i = float(grp["Refinery_Crude_Inputs_kbbl_per_Day"].mean())
        c_start = float(grp.sort_values("Report_Month").iloc[0]["Operable_Capacity_kbbl_per_Day"])
        c_end = float(grp.sort_values("Report_Month").iloc[-1]["Operable_Capacity_kbbl_per_Day"])
        c_max_q2 = float(grp[grp["Report_Month"].isin(["2025-04", "2025-05", "2025-06"])]["Refinery_Utilization_Pct"].mean())
        imp_dep = float(100.0 * pm_agg.loc[padd, "Crude_Imp"] / pm_agg.loc[padd, "Crude_Inputs_Mo"])
        padd_ref[str(padd)] = {
            "capacity": c,
            "inputs": i,
            "util_pct": 100.0 * i / c,
            "cap_share_pct": 100.0 * c / avg_cap,
            "cap_start": c_start,
            "cap_end": c_end,
            "cap_delta": c_end - c_start,
            "q2_2025_util": c_max_q2,
            "import_dep_pct": imp_dep,
            "fuel_prod": float(grp["Total_Fuel_Production_kbbl"].sum()),
        }

    ref_q = ref.merge(dd[["Report_Month", "Year", "Quarter"]], on="Report_Month")
    q_df = ref_q.groupby(["Year", "Quarter"], sort=True).agg(
        Cap=("Operable_Capacity_kbbl_per_Day", "sum"),
        Inputs=("Refinery_Crude_Inputs_kbbl_per_Day", "sum"),
        Fuel=("Total_Fuel_Production_kbbl", "sum"),
    ).reset_index()
    q_df["Cap_kbbl_d"] = q_df["Cap"] / 3.0
    q_df["Inputs_kbbl_d"] = q_df["Inputs"] / 3.0
    q_df["Util_Pct"] = 100.0 * q_df["Inputs_kbbl_d"] / q_df["Cap_kbbl_d"]
    q_df["Label"] = q_df["Year"].astype(str) + " " + q_df["Quarter"]

    yield_cols = [
        ("Gasoline", "Gasoline_Prod_kbbl"),
        ("Diesel & Distillate", "Diesel_Distillate_Prod_kbbl"),
        ("Jet Fuel", "Jet_Fuel_Prod_kbbl"),
        ("Asphalt & Road Oil", "Asphalt_RoadOil_Prod_kbbl"),
        ("Residual Fuel", "Residual_HeavyFuel_Prod_kbbl"),
        ("Propane", "Propane_Prod_kbbl"),
    ]
    yield_shares = []
    tracked_sum = 0.0
    for label, col in yield_cols:
        val = float(ref[col].sum())
        tracked_sum += val
        yield_shares.append({"name": label, "kbbl": val, "pct": 100.0 * val / tot_fuel})
    other_val = tot_fuel - tracked_sum
    yield_shares.append({"name": "Other Products & NGLs", "kbbl": other_val, "pct": 100.0 * other_val / tot_fuel})

    # Prices
    pm_y = monthly_df
    crack_24 = float(pm_y.loc[pm_y["Year"] == 2024, "Crack_321"].mean())
    crack_25 = float(pm_y.loc[pm_y["Year"] == 2025, "Crack_321"].mean())
    wti_24 = float(pm_y.loc[pm_y["Year"] == 2024, "WTI_Crude_USD_per_BBL"].mean())
    wti_25 = float(pm_y.loc[pm_y["Year"] == 2025, "WTI_Crude_USD_per_BBL"].mean())

    ctry_costs_df = pc.groupby("Country")["Landed_Cost_USD_per_BBL"].agg(["count", "mean"]).sort_values("mean", ascending=False)
    country_costs = [
        {"country": str(idx), "count": int(r["count"]), "mean": float(r["mean"])}
        for idx, r in ctry_costs_df.iterrows()
    ]

    ctry_tot = imp.groupby("Supplier_Country")["Quantity_Thousand_Barrels"].sum()

    return PetroflowData(
        total_imports_kbbl=total_imp,
        total_shipments=len(imp),
        total_countries=int(imp["Supplier_Country"].nunique()),
        avg_monthly_imports_kbbl=total_imp / 24.0,
        imports_2024_kbbl=imp_2024,
        imports_2025_kbbl=imp_2025,
        imports_yoy_pct=100.0 * (imp_2025 - imp_2024) / imp_2024,
        crude_imports_kbbl=crude_imp,
        refined_imports_kbbl=refined_imp,
        crude_share_pct=100.0 * crude_imp / total_imp,
        hhi_all=hhi_all,
        hhi_2024=hhi_24,
        hhi_2025=hhi_25,
        cr1_canada_pct=cr1_can,
        cr1_canada_2024_pct=cr1_24,
        cr1_canada_2025_pct=cr1_25,
        cr5_pct=cr5,
        canada_hhi_contrib=can_contrib,
        rest_hhi_contrib=hhi_all - can_contrib,
        dq_gulf_typo_rows=dq_gulf,
        dq_country_std_rows=dq_ctry,
        dq_missing_qty_rows=dq_miss,
        dq_zero_qty_rows=dq_zero,
        dq_possible_dup_rows=dq_dup,
        nodup_imports_kbbl=nodup_vol,
        nodup_hhi=hhi_nd,
        nodup_canada_pct=can_nd,
        top_countries=top_countries,
        top_importers=top_importers,
        padd_imports=padd_imports,
        monthly_series=monthly_df,
        total_domestic_kbbl=tot_dom,
        domestic_2024_kbbl=dom_24,
        domestic_2025_kbbl=dom_25,
        mode_shares=mode_shares,
        top_corridors=top_corridors,
        padd_net_flows=padd_net,
        avg_capacity_kbbl_d=avg_cap,
        avg_inputs_kbbl_d=avg_inp,
        avg_utilization_pct=avg_util,
        total_fuel_prod_kbbl=tot_fuel,
        padd_refining=padd_ref,
        quarterly_refining=q_df,
        yield_shares=yield_shares,
        avg_wti=float(pm_c["WTI_Crude_USD_per_BBL"].mean()),
        avg_brent=float(pm_c["Brent_Crude_USD_per_BBL"].mean()),
        avg_opec_landed=float(pm_c["OPEC_Avg_Landed_Cost_BBL"].mean()),
        avg_non_opec_landed=float(pm_c["Non_OPEC_Avg_Landed_Cost_BBL"].mean()),
        opec_spread=float((pm_c["OPEC_Avg_Landed_Cost_BBL"] - pm_c["Non_OPEC_Avg_Landed_Cost_BBL"]).mean()),
        avg_gulf_gas=float(pm_c["Gulf_Gasoline_USD_per_BBL"].mean()),
        avg_ny_gas=float(pm_c["NY_Gasoline_USD_per_BBL"].mean()),
        avg_la_gas=float(pm_c["LA_Gasoline_USD_per_BBL"].mean()),
        avg_gulf_diesel=float(pm_c["Gulf_Diesel_USD_per_BBL"].mean()),
        avg_la_diesel=float(pm_c["LA_Diesel_USD_per_BBL"].mean()),
        avg_crack_321=float(pm_c["Crack_321"].mean()),
        crack_2024=crack_24,
        crack_2025=crack_25,
        crack_peak=float(pm_c["Crack_321"].max()),
        wti_2024=wti_24,
        wti_2025=wti_25,
        la_gulf_gas_spread=float((pm_c["LA_Gasoline_USD_per_BBL"] - pm_c["Gulf_Gasoline_USD_per_BBL"]).mean()),
        corr_gulf_gas_wti=float(pm_c["Gulf_Gasoline_USD_per_BBL"].corr(pm_c["WTI_Crude_USD_per_BBL"])),
        corr_la_gas_wti=float(pm_c["LA_Gasoline_USD_per_BBL"].corr(pm_c["WTI_Crude_USD_per_BBL"])),
        country_landed_costs=country_costs,
        canada_total_kbbl=float(ctry_tot.get("Canada", 0.0)),
        mexico_total_kbbl=float(ctry_tot.get("Mexico", 0.0)),
        saudi_total_kbbl=float(ctry_tot.get("Saudi Arabia", 0.0)),
        brazil_total_kbbl=float(ctry_tot.get("Brazil", 0.0)),
        iraq_total_kbbl=float(ctry_tot.get("Iraq", 0.0)),
        opec_total_kbbl=float(imp.loc[imp["Market_Bloc"] == "OPEC", "Quantity_Thousand_Barrels"].sum()),
    )


if __name__ == "__main__":
    d = load_petroflow_data()
    print(f"Total Imports: {d.total_imports_kbbl:,.0f} KBbl | HHI: {d.hhi_all:,.1f} (Canada {d.cr1_canada_pct:.2f}% -> {d.canada_hhi_contrib:,.1f})")
    print(f"No-Dup Sensitivity: {d.nodup_imports_kbbl:,.0f} KBbl | HHI: {d.nodup_hhi:,.1f} (Canada {d.nodup_canada_pct:.2f}%)")
    print(f"Domestic Moved: {d.total_domestic_kbbl:,.0f} KBbl | Pipeline: {d.mode_shares['Pipeline']['share_pct']:.2f}%")
    print(f"Refining Avg Cap: {d.avg_capacity_kbbl_d:,.1f} KBbl/d | Util: {d.avg_utilization_pct:.2f}%")
    print(f"Crack 3-2-1: ${d.avg_crack_321:.2f}/BBL (2024=${d.crack_2024:.2f} -> 2025=${d.crack_2025:.2f})")
