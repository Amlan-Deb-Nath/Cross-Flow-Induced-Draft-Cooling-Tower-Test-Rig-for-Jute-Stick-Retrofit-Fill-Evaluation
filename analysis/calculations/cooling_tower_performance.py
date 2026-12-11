"""Analytical cooling tower performance, psychrometrics, and porous-media baseline.

Computes:
1. Saturated moist-air enthalpy, wet-bulb/humidity-ratio relations (1 atm = 101.325 kPa).
2. Cooling range, approach, effectiveness, water-side heat rejection, L/G ratio,
   4-point Chebyshev Merkel number (KaV/L), and evaporation loss.
3. Maximum cooling range limited by the 9 kW (2 x 4.5 kW) immersion heater capacity.
4. Analytical dry-air fill pressure drop baseline (C2 = 8 m^-1, L = 0.30 m).

Note: All calculations here are analytical design/planning estimates based on
assumed operating conditions and CAD dimensions, NOT experimental measurements.
"""

from __future__ import annotations

import csv
import math
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Constants
P_ATM_KPA = 101.325
CP_WATER = 4.186      # kJ/(kg*K)
HEATER_KW = 9.0       # 2 x 4.5 kW immersion heaters
AIR_DENSITY = 1.15    # kg/m^3 (ambient design basis ~30 C)
FILL_FACE_AREA = 0.24 # m^2 (400 x 600 mm)
FILL_DEPTH = 0.30     # m
STACK_DIAM = 0.35     # m
STACK_AREA = math.pi * (STACK_DIAM / 2.0) ** 2


def sat_vapor_pressure_kpa(temp_c: float) -> float:
    """Magnus-Tetens saturation vapor pressure of water (kPa) for 0-60 C."""
    return 0.61078 * math.exp((17.27 * temp_c) / (temp_c + 237.3))


def humidity_ratio(temp_c: float, rh: float, p_kpa: float = P_ATM_KPA) -> float:
    """Humidity ratio omega (kg water / kg dry air)."""
    pv = rh * sat_vapor_pressure_kpa(temp_c)
    return 0.621945 * pv / (p_kpa - pv)


def moist_air_enthalpy_kj_kg(temp_c: float, omega: float) -> float:
    """Moist-air enthalpy (kJ / kg dry air) referenced to 0 C dry air."""
    return 1.006 * temp_c + omega * (2501.0 + 1.86 * temp_c)


def saturated_air_enthalpy(temp_c: float, p_kpa: float = P_ATM_KPA) -> float:
    """Enthalpy of saturated air at temperature temp_c (kJ / kg dry air)."""
    return moist_air_enthalpy_kj_kg(temp_c, humidity_ratio(temp_c, 1.0, p_kpa))


def merkel_chebyshev_4pt(
    tw_in: float,
    tw_out: float,
    ma_kg_s: float,
    mw_kg_s: float,
    ha_in: float,
) -> dict:
    """Evaluate 4-point Chebyshev approximation of KaV/L for counter/cross-flow baseline."""
    r = tw_in - tw_out
    q_kw = mw_kg_s * CP_WATER * r
    ha_out = ha_in + q_kw / ma_kg_s
    fractions = [0.1, 0.4, 0.6, 0.9]
    tw_pts = [tw_out + f * r for f in fractions]
    inv_dh = []
    dh_vals = []
    for f, tw in zip(fractions, tw_pts):
        hs = saturated_air_enthalpy(tw)
        ha = ha_in + f * (ha_out - ha_in)
        dh = hs - ha
        dh_vals.append(dh)
        inv_dh.append(1.0 / dh)
    kavl = (CP_WATER * r / 4.0) * sum(inv_dh)
    return {
        "range_k": r,
        "q_kw": q_kw,
        "lg_ratio": mw_kg_s / ma_kg_s,
        "ha_in": ha_in,
        "ha_out": ha_out,
        "tw_pts": tw_pts,
        "dh_vals": dh_vals,
        "KaV_L": kavl,
    }


def main() -> None:
    repo = pathlib.Path(__file__).resolve().parents[2]
    out_csv = repo / "analysis" / "performance_analysis" / "analytical_operating_envelope.csv"
    out_fig = repo / "analysis" / "performance_analysis" / "heater_limit_and_merkel_illustrative.png"
    base_csv = repo / "simulation" / "results" / "analytical_baseline_hand_calc.csv"

    # 1. Worked example verification
    v_face = 1.5
    ma = AIR_DENSITY * v_face * FILL_FACE_AREA
    mw = 20.0 / 60.0  # 20 L/min (~0.3333 kg/s)
    omega_in = humidity_ratio(30.0, 0.70)
    ha_in = moist_air_enthalpy_kj_kg(30.0, omega_in)
    res = merkel_chebyshev_4pt(tw_in=45.0, tw_out=39.0, ma_kg_s=ma, mw_kg_s=mw, ha_in=ha_in)
    print("Worked Example Check (30 C DB / 70% RH, v=1.5 m/s, 20 L/min, 45->39 C):")
    print(f"  ma={ma:.3f} kg/s, mw={mw:.3f} kg/s, L/G={res['lg_ratio']:.2f}")
    print(f"  Q={res['q_kw']:.2f} kW, ha_in={res['ha_in']:.2f}, ha_out={res['ha_out']:.2f} kJ/kg")
    print(f"  Chebyshev dH = {[round(x, 1) for x in res['dh_vals']]} kJ/kg -> KaV/L = {res['KaV_L']:.3f}")

    # 2. Heater limit envelope table (10 to 30 L/min)
    flows_lpm = [10, 15, 20, 25, 30]
    rows = []
    for fl in flows_lpm:
        mw_i = fl / 60.0
        max_r = HEATER_KW / (mw_i * CP_WATER)
        rows.append([fl, round(mw_i, 4), round(max_r, 2)])
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Water_Flow_L_min", "Water_Mass_Flow_kg_s", "Max_Range_at_9kW_K"])
        w.writerows(rows)

    # 3. Analytical dry-air fill pressure drop baseline (C2 = 8 m^-1, L = 0.30 m)
    c2_fill = 8.0
    k_fill = c2_fill * FILL_DEPTH
    base_rows = []
    for vf in [1.0, 1.5, 2.0, 2.5]:
        ma_i = AIR_DENSITY * vf * FILL_FACE_AREA
        v_stack = ma_i / (AIR_DENSITY * STACK_AREA)
        dp_fill = k_fill * 0.5 * AIR_DENSITY * vf ** 2
        base_rows.append([vf, round(ma_i, 3), round(v_stack, 2), round(dp_fill, 2)])
    with base_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Face_Velocity_m_s", "Air_Mass_Flow_kg_s", "Mean_Stack_Velocity_m_s", "Analytical_Fill_dP_Pa"])
        w.writerows(base_rows)

    # 4. Generate 2-panel analytical design-envelope figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=200)
    fig.patch.set_facecolor("white")

    # Panel A: 9 kW Heater Thermal Limit
    q_lpm = np.linspace(8, 32, 120)
    mw_arr = q_lpm / 60.0
    r_max = HEATER_KW / (mw_arr * CP_WATER)
    r_45 = 4.5 / (mw_arr * CP_WATER)
    ax1.plot(q_lpm, r_max, color="#b91c1c", lw=2.4, label="Full Heater Capacity (2 × 4.5 kW = 9.0 kW)")
    ax1.plot(q_lpm, r_45, color="#2563eb", lw=1.8, ls="--", label="Single Heater (4.5 kW)")
    ax1.fill_between(q_lpm, 0, r_max, color="#fee2e2", alpha=0.45, label="Feasible Steady-State Test Envelope")
    for fl in [10, 20, 30]:
        rm = HEATER_KW / ((fl / 60.0) * CP_WATER)
        ax1.scatter([fl], [rm], color="#7f1d1d", zorder=5, s=38)
        ax1.annotate(f"{fl} L/min\n({rm:.1f} K max)", xy=(fl, rm), xytext=(fl + 0.8, rm + 1.0),
                     fontsize=8.2, fontweight="bold", color="#7f1d1d")
    ax1.set_title("A. Heater-Limited Maximum Cooling Range", fontsize=11, fontweight="bold", pad=10)
    ax1.set_xlabel("Circulating Water Flow Rate (L/min)", fontsize=9.5)
    ax1.set_ylabel("Maximum Cooling Range, R = Tw,in - Tw,out (K)", fontsize=9.5)
    ax1.set_xlim(8, 33)
    ax1.set_ylim(0, 17.5)
    ax1.grid(True, ls=":", alpha=0.6)
    ax1.legend(loc="upper right", fontsize=8)

    # Panel B: Worked Example Enthalpy Driving Force (Chebyshev Integration)
    tw_curve = np.linspace(38.5, 45.5, 60)
    hs_curve = [saturated_air_enthalpy(t) for t in tw_curve]
    tw_line = np.array([39.0, 45.0])
    ha_line = np.array([res["ha_in"], res["ha_out"]])
    ax2.plot(tw_curve, hs_curve, color="#0f766e", lw=2.4, label="Saturated Air Enthalpy, h_s(T_w)")
    ax2.plot(tw_line, ha_line, color="#d97706", lw=2.2, label="Air Operating Line, h_a (L/G = 0.81)")
    for f, tw, dh in zip([0.1, 0.4, 0.6, 0.9], res["tw_pts"], res["dh_vals"]):
        hs_p = saturated_air_enthalpy(tw)
        ha_p = res["ha_in"] + f * (res["ha_out"] - res["ha_in"])
        ax2.plot([tw, tw], [ha_p, hs_p], color="#475569", lw=1.2, ls="--")
        ax2.scatter([tw, tw], [ha_p, hs_p], color="#1e293b", s=22, zorder=5)
        ax2.text(tw, (ha_p + hs_p) / 2.0, f"{dh:.1f}", fontsize=7.5, ha="center", va="center",
                 bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="#cbd5e1", lw=0.7))
    ax2.set_title(f"B. Illustrative Merkel Driving Force (KaV/L ≈ {res['KaV_L']:.2f})",
                  fontsize=11, fontweight="bold", pad=10)
    ax2.set_xlabel("Local Water Temperature, T_w (°C)", fontsize=9.5)
    ax2.set_ylabel("Moist-Air Enthalpy (kJ/kg dry air)", fontsize=9.5)
    ax2.set_xlim(38.5, 45.5)
    ax2.set_ylim(70, 225)
    ax2.grid(True, ls=":", alpha=0.6)
    ax2.legend(loc="upper left", fontsize=8)

    fig.suptitle(
        "Analytical Design Envelope & Worked Example (Pre-Experimental Planning Calculations — Not Measured Data)",
        fontsize=10.5, fontweight="bold", color="#334155", y=0.99
    )
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(out_fig, dpi=200)
    plt.close(fig)
    print("Saved:", out_csv)
    print("Saved:", base_csv)
    print("Saved:", out_fig)


if __name__ == "__main__":
    main()
