import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from utils import init_data, inject_css, sidebar_brand, chart_layout
from utils import GOLD, TEAL, RED, BLUE, PURPLE, MUTED, BORDER

st.set_page_config(
    page_title="HR Metrics — Umroh & Haji",
    page_icon="🕌",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_data()
inject_css()
sidebar_brand()

# ── Header ──────────────────────────────────────────────────────────────────
st.title("📊 Ringkasan Utama")
st.caption("Kondisi SDM Wifa Tour & Travel — periode Juni 2025")

# ── Alert Prioritas ──────────────────────────────────────────────────────────
st.markdown("##### ⚠️ Alert Prioritas")
st.markdown("""
<div class="alert-kritis">🔴 Dokumen keberangkatan paket Makkah Gold belum lengkap (85%)</div>
<div class="alert-kritis">🔴 2 muthawif belum menyelesaikan training wajib sebelum keberangkatan</div>
<div class="alert-perhatian">🟡 Beban kerja divisi Admin mencapai 92 — mendekati batas kritis</div>
<div class="alert-perhatian">🟡 NPS jamaah bulan Juni turun 5 poin dari bulan lalu</div>
""", unsafe_allow_html=True)

st.divider()

# ── KPI Row 1 ────────────────────────────────────────────────────────────────
st.markdown("##### 📌 Metrik Utama")
c1, c2, c3, c4 = st.columns(4)
c1.metric("👥 Karyawan Aktif",    "41 orang",  "dari 45 total")
c2.metric("✅ Attendance Rate",   "87%",       "-3% dari target 90%")
c3.metric("🎯 Guide Readiness",   "78%",       "-7% dari target 85%")
c4.metric("👫 Staff : Jamaah",    "1 : 15",    "Target ≤ 1:12")

# ── KPI Row 2 ────────────────────────────────────────────────────────────────
c5, c6, c7, c8 = st.columns(4)
c5.metric("📄 Doc. Completion",   "92%",       "+2% dari bulan lalu")
c6.metric("⭐ Jamaah NPS",        "40 poin",   "-5 dari bulan lalu")
c7.metric("⚡ Workload Index",    "92 / 100",  "Admin — kritis")
c8.metric("📉 Turnover Rate",     "4.4%",      "+2.2% dari bulan lalu")

st.divider()

# ── Charts ────────────────────────────────────────────────────────────────────
col_l, col_r = st.columns(2)

# Chart 1 — Attendance Trend
with col_l:
    st.markdown("**Tren Attendance Rate (6 Bulan)**")
    df = st.session_state.df_attendance
    fig = go.Figure()
    palette = {"Muthawif": GOLD, "Tour Leader": TEAL, "Admin": BLUE, "CS": PURPLE}
    for div, color in palette.items():
        fig.add_trace(go.Scatter(
            x=df["Bulan"], y=df[div], name=div,
            line=dict(color=color, width=2), mode="lines",
        ))
    lay = chart_layout(height=280)
    lay["yaxis"]["range"] = [74, 100]
    lay["yaxis"]["ticksuffix"] = "%"
    fig.update_layout(**lay)
    st.plotly_chart(fig, use_container_width=True)

# Chart 2 — Employee per Division
with col_r:
    st.markdown("**Komposisi Karyawan per Divisi**")
    divisi = ["Muthawif", "Tour Leader", "Admin", "CS"]
    fig2 = go.Figure(data=[
        go.Bar(name="Total",      x=divisi, y=[20, 8, 10, 7], marker_color=MUTED,  marker_line_width=0),
        go.Bar(name="Aktif",      x=divisi, y=[18, 7, 10, 6], marker_color=GOLD,   marker_line_width=0),
        go.Bar(name="Siap Tugas", x=divisi, y=[15, 6, 10, 5], marker_color=TEAL,   marker_line_width=0),
    ])
    lay2 = chart_layout(height=280)
    lay2["barmode"] = "group"
    fig2.update_layout(**lay2)
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# ── Summary Table ─────────────────────────────────────────────────────────────
st.markdown("**Ringkasan Status per Divisi**")
summary = pd.DataFrame({
    "Divisi":        ["Muthawif", "Tour Leader", "Admin", "CS"],
    "Total SDM":     [20, 8, 10, 7],
    "Aktif":         [18, 7, 10, 6],
    "Attendance":    ["87%", "91%", "88%", "85%"],
    "Beban Kerja":   ["85/100", "78/100", "92/100", "70/100"],
    "Status Beban":  ["⚠️ Perhatian", "⚠️ Perhatian", "🔴 Kritis", "✅ Aman"],
    "Turnover Rate": ["2.2%", "0%", "8.9%", "0%"],
})
st.dataframe(summary, use_container_width=True, hide_index=True)
