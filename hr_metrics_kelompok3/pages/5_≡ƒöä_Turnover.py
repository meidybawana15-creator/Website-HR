import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from utils import init_data, inject_css, sidebar_brand, chart_layout, get_status_badge
from utils import GOLD, TEAL, RED, BLUE, MUTED, BORDER

st.set_page_config(page_title="Turnover | HR Metrics", page_icon="🔄", layout="wide")
init_data()
inject_css()
sidebar_brand()

st.title("🔄 Retensi & Analisis Turnover")
st.caption("Monitoring karyawan keluar, risiko resign, eNPS, dan program retensi")

# ── KPI Cards ────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("📉 Turnover Rate (Jun)",  "4.4%",     "+2.2% dari bulan lalu")
c2.metric("💼 eNPS Karyawan",        "32 poin",  "Target ≥ 40")
c3.metric("⚠️ Risiko Resign Tinggi", "2 orang",  "Perlu intervensi segera")
c4.metric("🔒 Retention Rate",       "95.6%",    "Target ≥ 97%")

st.divider()

# ── Charts ────────────────────────────────────────────────────────────────────
col_l, col_r = st.columns([1.5, 1])

with col_l:
    st.markdown("**Tren Turnover vs Rekrutmen (6 Bulan)**")
    df_tv = st.session_state.df_turnover
    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Karyawan Keluar", x=df_tv["Bulan"], y=df_tv["Keluar"],
        marker_color=RED, marker_line_width=0,
    ))
    fig.add_trace(go.Bar(
        name="Rekrutmen Baru", x=df_tv["Bulan"], y=df_tv["Masuk"],
        marker_color=TEAL, marker_line_width=0,
    ))
    fig.add_trace(go.Scatter(
        name="Turnover Rate (%)", x=df_tv["Bulan"], y=df_tv["Rate (%)"],
        yaxis="y2", line=dict(color=GOLD, width=2, dash="dot"),
        mode="lines+markers", marker=dict(size=6),
    ))
    lay = chart_layout(height=280)
    lay["barmode"] = "group"
    lay["yaxis2"] = dict(
        overlaying="y", side="right",
        showgrid=False, ticksuffix="%",
        range=[0, 12], color=GOLD,
    )
    fig.update_layout(**lay)
    st.plotly_chart(fig, use_container_width=True)

    # Turnover Rate Line
    st.markdown("**Tren Turnover Rate (%)**")
    fig2 = go.Figure(go.Scatter(
        x=df_tv["Bulan"], y=df_tv["Rate (%)"],
        line=dict(color=RED, width=2),
        fill="tozeroy",
        fillcolor="rgba(231,76,60,0.12)",
        mode="lines+markers",
        marker=dict(size=6, color=RED),
        text=[f"{v}%" for v in df_tv["Rate (%)"]],
        textposition="top center",
    ))
    lay2 = chart_layout(height=180, show_legend=False)
    lay2["yaxis"]["ticksuffix"] = "%"
    lay2["yaxis"]["range"] = [0, 10]
    fig2.add_hline(y=5, line_dash="dash", line_color=GOLD,
                   annotation_text="Batas wajar 5%", annotation_position="right")
    fig2.update_layout(**lay2)
    st.plotly_chart(fig2, use_container_width=True)

with col_r:
    st.markdown("**Analisis Risiko Resign**")
    df_k = st.session_state.df_karyawan.copy()
    df_k_sorted = df_k.sort_values(
        "Risiko Keluar",
        key=lambda x: x.map({"Tinggi": 0, "Sedang": 1, "Rendah": 2})
    )

    for _, row in df_k_sorted.iterrows():
        risk = row["Risiko Keluar"]
        border_color = RED if risk == "Tinggi" else (GOLD if risk == "Sedang" else TEAL)
        risk_cls = "badge-kritis" if risk == "Tinggi" else \
                   ("badge-perhatian" if risk == "Sedang" else "badge-aman")

        abs_score  = row["Absensi (%)"]
        bk_score   = row["Beban Kerja"]
        masa_score = row["Masa Kerja"]
        perf_score = row["Performa"]

        st.markdown(f"""
        <div style='padding:10px 14px;margin-bottom:8px;background:{BORDER}22;
                    border-radius:8px;border-left:3px solid {border_color}'>
            <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:4px'>
                <span style='font-weight:600;font-size:13px;color:#E8EDF2'>{row['Nama']}</span>
                <span class='badge {risk_cls}'>{risk}</span>
            </div>
            <div style='font-size:11px;color:{MUTED};margin-bottom:5px'>{row['Divisi']} · {masa_score} thn masa kerja</div>
            <div style='display:flex;gap:12px;font-size:11px;color:{MUTED}'>
                <span>Absensi: <b style='color:#E8EDF2'>{abs_score}%</b></span>
                <span>Beban: <b style='color:#E8EDF2'>{bk_score}</b></span>
                <span>Performa: <b style='color:#E8EDF2'>{perf_score}</b></span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Risk Summary
    risk_counts = df_k["Risiko Keluar"].value_counts()
    fig3 = go.Figure(go.Pie(
        labels=risk_counts.index.tolist(),
        values=risk_counts.values.tolist(),
        hole=0.55,
        marker=dict(
            colors=[RED if l == "Tinggi" else GOLD if l == "Sedang" else TEAL
                    for l in risk_counts.index],
            line=dict(width=0),
        ),
        textinfo="label+value",
        textfont=dict(size=10),
    ))
    lay3 = chart_layout(height=200, show_legend=False)
    lay3.pop("xaxis", None)
    lay3.pop("yaxis", None)
    fig3.update_layout(**lay3)
    st.markdown("**Distribusi Risiko Resign**")
    st.plotly_chart(fig3, use_container_width=True)

st.divider()

# ── Rekomendasi HR ────────────────────────────────────────────────────────────
st.markdown("**💡 Rekomendasi Tindakan HR**")
recs = [
    ("🔴", "Intervensi Segera",    "Lakukan sesi 1-on-1 dengan EMP-003 (Budi Santoso) dan EMP-006 (Nur Halimah) untuk memahami penyebab risiko tinggi."),
    ("🟡", "Redistribusi Beban",   "Kurangi beban kerja Admin dengan hiring tambahan atau redistribusi tugas ke divisi lain."),
    ("🟡", "Program Retensi",      "Buat program reward & recognition untuk karyawan dengan masa kerja < 2 tahun."),
    ("✅", "Training Rutin",        "Pastikan semua muthawif menyelesaikan training wajib sebelum musim keberangkatan."),
    ("✅", "eNPS Survey",           "Lakukan survei eNPS bulanan untuk memantau kepuasan karyawan secara berkala."),
]
for icon, title, desc in recs:
    st.markdown(f"""
    <div style='padding:10px 14px;margin-bottom:8px;background:{BORDER}22;border-radius:8px'>
        <span style='font-size:14px'>{icon}</span>
        <strong style='color:#E8EDF2;margin-left:6px'>{title}</strong>
        <div style='font-size:12px;color:{MUTED};margin-top:4px;padding-left:20px'>{desc}</div>
    </div>
    """, unsafe_allow_html=True)
