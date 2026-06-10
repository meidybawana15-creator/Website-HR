import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from utils import init_data, inject_css, sidebar_brand, chart_layout
from utils import GOLD, TEAL, RED, BLUE, MUTED, BORDER

st.set_page_config(page_title="Layanan | HR Metrics", page_icon="🌙", layout="wide")
init_data()
inject_css()
sidebar_brand()

st.title("🌙 Layanan & Kepuasan Jamaah")
st.caption("NPS jamaah, keluhan, skor performa layanan, dan kepuasan keseluruhan")

# ── KPI Cards ────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("⭐ Jamaah NPS",        "40 poin",  "-5 dari bulan lalu")
c2.metric("🎯 Skor Layanan",      "82 / 100", "Target > 85")
c3.metric("📋 Total Keluhan",     "7 kasus",  "4 masih proses")
c4.metric("💛 Rating Kepuasan",   "4.1 / 5.0","Target ≥ 4.5")

st.divider()

# ── NPS Chart + Keluhan ───────────────────────────────────────────────────────
col_l, col_r = st.columns([1, 1.4])

with col_l:
    st.markdown("**Distribusi NPS Jamaah**")
    st.caption("NPS = % Promoter − % Detractor = **40 poin**")

    fig = go.Figure(go.Pie(
        labels=["Promoter (9–10)", "Passive (7–8)", "Detractor (0–6)"],
        values=[55, 30, 15],
        hole=0.62,
        marker=dict(colors=[TEAL, GOLD, RED], line=dict(width=0)),
        textinfo="label+percent",
        textfont=dict(size=10, color=MUTED),
        insidetextorientation="horizontal",
    ))
    fig.add_annotation(
        text="NPS<br><b style='font-size:20px'>40</b>",
        x=0.5, y=0.5, showarrow=False,
        font=dict(size=14, color="#E8EDF2"),
    )
    lay = chart_layout(height=280, show_legend=True)
    lay.pop("xaxis", None)
    lay.pop("yaxis", None)
    fig.update_layout(**lay)
    st.plotly_chart(fig, use_container_width=True)

    # NPS Trend
    st.markdown("**Tren NPS 6 Bulan**")
    months_nps = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun"]
    nps_vals   = [35, 42, 38, 45, 45, 40]
    fig_nps = go.Figure(go.Scatter(
        x=months_nps, y=nps_vals,
        line=dict(color=GOLD, width=2),
        fill="tozeroy",
        fillcolor="rgba(245,166,35,0.12)",
        mode="lines+markers",
        marker=dict(size=6, color=GOLD),
    ))
    lay2 = chart_layout(height=180, show_legend=False)
    lay2["yaxis"]["range"] = [0, 60]
    fig_nps.add_hline(y=50, line_dash="dash", line_color=TEAL,
                      annotation_text="Target 50", annotation_position="right")
    fig_nps.update_layout(**lay2)
    st.plotly_chart(fig_nps, use_container_width=True)

with col_r:
    st.markdown("**Keluhan Terbaru Jamaah**")
    df_fb = st.session_state.df_feedback

    for _, row in df_fb.iterrows():
        st_color = TEAL if row["Status"] == "Selesai" else GOLD
        nps_cls  = "badge-kritis" if row["NPS"] == "Detractor" else \
                   ("badge-perhatian" if row["NPS"] == "Passive" else "badge-aman")
        st.markdown(f"""
        <div style='padding:10px 14px;margin-bottom:8px;background:{BORDER}22;
                    border-radius:8px;border-left:3px solid {st_color}'>
            <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:4px'>
                <span style='font-weight:600;font-size:13px;color:#E8EDF2'>{row['Jamaah']}</span>
                <span style='font-size:11px;font-weight:600;color:{st_color}'>{row['Status']}</span>
            </div>
            <div style='font-size:12px;color:{MUTED};margin-bottom:5px'>{row['Keluhan']}</div>
            <span class='badge {nps_cls}' style='font-size:10px'>{row['NPS']}</span>
        </div>
        """, unsafe_allow_html=True)

    # Add complaint form
    with st.expander("+ Tambah Keluhan Baru"):
        j_nama = st.text_input("Nama Jamaah", key="new_j")
        j_kel  = st.text_area("Keluhan", height=60, key="new_kel")
        j_nps  = st.selectbox("NPS", ["Promoter", "Passive", "Detractor"], key="new_nps")
        if st.button("Simpan Keluhan"):
            new_row = pd.DataFrame([{
                "Jamaah": j_nama, "Keluhan": j_kel,
                "Status": "Proses", "NPS": j_nps
            }])
            st.session_state.df_feedback = pd.concat(
                [st.session_state.df_feedback, new_row], ignore_index=True
            )
            st.success("✅ Keluhan berhasil ditambahkan!")
            st.rerun()

st.divider()

# ── Service Score per Dimensi ─────────────────────────────────────────────────
st.markdown("**Skor Performa Layanan per Dimensi**")
dims   = ["Responsivitas", "Ketepatan Waktu", "Komunikasi", "Penanganan Masalah", "Sikap Profesional"]
scores = [80, 85, 82, 76, 88]
targets= [85, 85, 85, 85, 85]

fig3 = go.Figure()
fig3.add_trace(go.Bar(
    name="Skor Aktual", x=dims, y=scores,
    marker_color=[TEAL if s >= t else (GOLD if s >= t*0.9 else RED) for s, t in zip(scores, targets)],
    marker_line_width=0,
    text=scores, textposition="outside",
))
fig3.add_trace(go.Scatter(
    name="Target (85)", x=dims, y=targets,
    mode="lines+markers",
    line=dict(color=GOLD, width=1.5, dash="dot"),
    marker=dict(size=4),
))
lay3 = chart_layout(height=250)
lay3["yaxis"]["range"] = [0, 105]
fig3.update_layout(**lay3)
st.plotly_chart(fig3, use_container_width=True)

# ── Document Completion ───────────────────────────────────────────────────────
st.markdown("**Status Kelengkapan Dokumen Paket Aktif**")
doc_data = {
    "Paket":       ["Makkah Gold Jun", "Madinah Silver Jul", "Reguler Jul"],
    "Total Jamaah":[45, 30, 60],
    "Dok. Lengkap":[38, 30, 55],
    "Completion":  ["85%", "100%", "92%"],
    "Status":      ["🔴 Belum Lengkap", "✅ Lengkap", "⚠️ Proses"],
}
st.dataframe(pd.DataFrame(doc_data), use_container_width=True, hide_index=True)
