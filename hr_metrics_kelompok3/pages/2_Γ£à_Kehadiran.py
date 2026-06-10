import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from utils import init_data, inject_css, sidebar_brand, chart_layout, get_status_badge
from utils import GOLD, TEAL, RED, BLUE, MUTED, BORDER

st.set_page_config(page_title="Kehadiran | HR Metrics", page_icon="✅", layout="wide")
init_data()
inject_css()
sidebar_brand()

st.title("✅ Kehadiran & Kesiapan SDM")
st.caption("Monitoring kedisiplinan dan kesiapan petugas lapangan")

# ── KPI Cards ────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("📊 Attendance Rate",     "87%",      "-3% dari target 90%")
c2.metric("🚫 Total Alfa (bulan)",  "12 hari",  "+3 dari bulan lalu")
c3.metric("⏰ Lembur (bulan ini)",  "48 jam",   "Normal")
c4.metric("🎯 Guide Readiness",     "78%",      "-7% dari target 85%")

st.divider()

# ── Attendance per Divisi + Trend Chart ──────────────────────────────────────
col_l, col_r = st.columns(2)

ATT_DIVISI = {
    "Muthawif":    {"rate": 87, "color": GOLD},
    "Tour Leader": {"rate": 91, "color": TEAL},
    "Admin":       {"rate": 88, "color": BLUE},
    "CS":          {"rate": 85, "color": "#A78BFA"},
}

with col_l:
    st.markdown("**Attendance Rate per Divisi (Juni)**")
    st.caption("Target ≥ 90%")
    for div, info in ATT_DIVISI.items():
        rate  = info["rate"]
        color = TEAL if rate >= 90 else (GOLD if rate >= 75 else RED)
        badge = get_status_badge(rate, 90, 75)
        col_a, col_b = st.columns([3, 1])
        with col_a:
            st.markdown(f"<small>{div}</small>", unsafe_allow_html=True)
            st.progress(rate / 100)
        with col_b:
            st.markdown(
                f"<div style='margin-top:22px;text-align:right'>{badge} "
                f"<span style='color:{color};font-weight:700;font-size:13px'>{rate}%</span></div>",
                unsafe_allow_html=True,
            )

with col_r:
    st.markdown("**Tren Kehadiran 6 Bulan**")
    df = st.session_state.df_attendance
    palette = {"Muthawif": GOLD, "Tour Leader": TEAL, "Admin": BLUE, "CS": "#A78BFA"}
    fig = go.Figure()
    for div, color in palette.items():
        fig.add_trace(go.Scatter(
            x=df["Bulan"], y=df[div], name=div,
            line=dict(color=color, width=2), mode="lines+markers",
            marker=dict(size=5),
        ))
    fig.add_hline(y=90, line_dash="dash", line_color=RED,
                  annotation_text="Target 90%", annotation_position="bottom right")
    lay = chart_layout(height=280)
    lay["yaxis"]["range"] = [74, 100]
    lay["yaxis"]["ticksuffix"] = "%"
    fig.update_layout(**lay)
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ── Employee Table ────────────────────────────────────────────────────────────
st.markdown("**Status Kehadiran & Kesiapan Karyawan**")

df_k = st.session_state.df_karyawan.copy()

# Filter
col_f1, col_f2 = st.columns([2, 2])
with col_f1:
    filter_div = st.multiselect("Filter Divisi", options=df_k["Divisi"].unique().tolist(),
                                default=df_k["Divisi"].unique().tolist())
with col_f2:
    filter_risiko = st.multiselect("Filter Risiko", options=["Rendah","Sedang","Tinggi"],
                                   default=["Rendah","Sedang","Tinggi"])

df_filtered = df_k[df_k["Divisi"].isin(filter_div) & df_k["Risiko Keluar"].isin(filter_risiko)]

# Display
for _, row in df_filtered.iterrows():
    abs_val  = row["Absensi (%)"]
    bk_val   = row["Beban Kerja"]
    abs_color = TEAL if abs_val >= 90 else (GOLD if abs_val >= 75 else RED)
    bk_color  = RED if bk_val > 90 else (GOLD if bk_val > 80 else TEAL)
    risk_cls  = "badge-kritis" if row["Risiko Keluar"]=="Tinggi" else \
                ("badge-perhatian" if row["Risiko Keluar"]=="Sedang" else "badge-aman")

    c1, c2, c3, c4, c5, c6 = st.columns([1, 2.5, 1.5, 1, 1.5, 1.5])
    c1.markdown(f"<small style='color:{MUTED}'>{row['ID']}</small>", unsafe_allow_html=True)
    c2.markdown(f"**{row['Nama']}** <small style='color:{MUTED}'>({row['Divisi']})</small>", unsafe_allow_html=True)
    c3.markdown(f"<span style='color:{abs_color};font-weight:700'>{abs_val}%</span> absensi", unsafe_allow_html=True)
    c4.markdown(f"<span style='color:{bk_color};font-weight:700'>{bk_val}</span> beban", unsafe_allow_html=True)
    c5.markdown(f"<small>Kesiapan: <b>{row['Kesiapan']}</b></small>", unsafe_allow_html=True)
    c6.markdown(f"<span class='badge {risk_cls}'>{row['Risiko Keluar']}</span>", unsafe_allow_html=True)

st.divider()

# ── Absensi Pattern ───────────────────────────────────────────────────────────
st.markdown("**Pola Absensi Bulanan (Estimasi)**")
months = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun"]
absensi_data = {
    "Hadir":  [410, 395, 388, 402, 418, 395],
    "Izin":   [18,  22,  25,  18,  14,  20],
    "Sakit":  [12,  18,  22,  15,  10,  18],
    "Alpha":  [5,   8,   10,  7,   4,   12],
    "Lembur": [25,  20,  18,  22,  28,  24],
}
fig2 = go.Figure()
bar_colors = [TEAL, BLUE, GOLD, RED, PURPLE := "#A78BFA"]
for i, (label, vals) in enumerate(absensi_data.items()):
    fig2.add_trace(go.Bar(
        name=label, x=months, y=vals,
        marker_color=bar_colors[i % len(bar_colors)], marker_line_width=0
    ))
lay2 = chart_layout(height=250)
lay2["barmode"] = "stack"
fig2.update_layout(**lay2)
st.plotly_chart(fig2, use_container_width=True)
