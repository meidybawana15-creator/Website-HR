import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from utils import init_data, inject_css, sidebar_brand, chart_layout, get_status_badge
from utils import GOLD, TEAL, RED, BLUE, MUTED

st.set_page_config(page_title="Performa | HR Metrics", page_icon="📈", layout="wide")
init_data()
inject_css()
sidebar_brand()

st.title("📈 Performa & Beban Kerja")
st.caption("KPI karyawan, produktivitas, dan distribusi beban kerja per divisi")

# ── KPI Cards ────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("🏆 Avg Skor Performa",    "80 / 100", "-5 dari target 85")
c2.metric("📚 Training Completion",  "73%",      "27% belum selesai")
c3.metric("⚡ Workload Tertinggi",   "92 / 100", "Divisi Admin — kritis")
c4.metric("📊 Produktivitas Avg",    "78%",      "-7% dari target")

st.divider()

# ── Charts ────────────────────────────────────────────────────────────────────
col_l, col_r = st.columns(2)

# Workload Horizontal Bar
with col_l:
    st.markdown("**Indeks Beban Kerja per Divisi**")
    st.caption("Aman ≤ 80  ·  Perhatian 80–90  ·  Kritis > 90")

    workload = {"Admin": 92, "Muthawif": 85, "Tour Leader": 78, "CS": 70}
    colors   = [RED if v > 90 else (GOLD if v > 80 else TEAL) for v in workload.values()]

    fig = go.Figure(go.Bar(
        y=list(workload.keys()),
        x=list(workload.values()),
        orientation="h",
        marker_color=colors,
        marker_line_width=0,
        text=[f"{v}/100" for v in workload.values()],
        textposition="outside",
        textfont=dict(size=11, color=MUTED),
    ))
    lay = chart_layout(height=260, show_legend=False)
    lay["xaxis"]["range"] = [0, 110]
    lay["xaxis"]["title"] = "Indeks (0–100)"
    lay["xaxis"]["showgrid"] = True
    lay["yaxis"]["showgrid"] = False
    fig.add_vline(x=80, line_dash="dash", line_color=GOLD,
                  annotation_text="Batas aman 80", annotation_position="top")
    fig.add_vline(x=90, line_dash="dash", line_color=RED,
                  annotation_text="Batas kritis 90", annotation_position="top")
    fig.update_layout(**lay)
    st.plotly_chart(fig, use_container_width=True)

# Performance Radar / Bar
with col_r:
    st.markdown("**Skor Performa per Dimensi (Avg)**")
    st.caption("Nilai rata-rata semua karyawan")
    dims   = ["Kualitas Layanan", "Kecepatan Kerja", "Komunikasi", "Inisiatif", "Ketepatan Waktu"]
    scores = [82, 78, 80, 72, 85]
    colors = [TEAL if s >= 85 else (GOLD if s >= 70 else RED) for s in scores]

    fig2 = go.Figure(go.Bar(
        x=dims, y=scores,
        marker_color=colors, marker_line_width=0,
        text=scores, textposition="outside",
        textfont=dict(size=11, color=MUTED),
    ))
    lay2 = chart_layout(height=260, show_legend=False)
    lay2["yaxis"]["range"] = [0, 110]
    fig2.add_hline(y=85, line_dash="dash", line_color=TEAL,
                   annotation_text="Target 85", annotation_position="right")
    fig2.update_layout(**lay2)
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# ── Per-Karyawan Table ────────────────────────────────────────────────────────
st.markdown("**Skor Performa & Beban Kerja Karyawan**")

df_k = st.session_state.df_karyawan.copy()

# Sort control
col_sort1, col_sort2 = st.columns([2, 2])
sort_col = col_sort1.selectbox("Urutkan berdasarkan", ["Performa", "Beban Kerja", "Absensi (%)"])
sort_asc = col_sort2.radio("Urutan", ["Tertinggi", "Terendah"], horizontal=True) == "Terendah"
df_k = df_k.sort_values(sort_col, ascending=sort_asc)

# Header
cols = st.columns([0.8, 2.5, 1.2, 1.5, 1.5, 1.5])
for col, lbl in zip(cols, ["ID", "Nama", "Divisi", "Performa", "Beban Kerja", "Status"]):
    col.markdown(f"<small style='color:{MUTED}'><b>{lbl}</b></small>", unsafe_allow_html=True)
st.markdown("---")

for _, row in df_k.iterrows():
    p = row["Performa"]
    b = row["Beban Kerja"]
    pc = TEAL if p >= 85 else (GOLD if p >= 70 else RED)
    bc = RED if b > 90 else (GOLD if b > 80 else TEAL)
    risk_cls = "badge-kritis" if row["Risiko Keluar"] == "Tinggi" else \
               ("badge-perhatian" if row["Risiko Keluar"] == "Sedang" else "badge-aman")

    c1, c2, c3, c4, c5, c6 = st.columns([0.8, 2.5, 1.2, 1.5, 1.5, 1.5])
    c1.markdown(f"<small style='color:{MUTED}'>{row['ID']}</small>", unsafe_allow_html=True)
    c2.markdown(f"**{row['Nama']}**", unsafe_allow_html=True)
    c3.markdown(f"<small>{row['Divisi']}</small>", unsafe_allow_html=True)

    # Performa progress
    c4.markdown(f"""
    <div style='display:flex;align-items:center;gap:6px;margin-top:4px'>
        <div style='flex:1;height:6px;background:#2A3F55;border-radius:3px;overflow:hidden'>
            <div style='width:{p}%;height:100%;background:{pc};border-radius:3px'></div>
        </div>
        <span style='color:{pc};font-weight:700;font-size:12px'>{p}</span>
    </div>""", unsafe_allow_html=True)

    # Beban Kerja progress
    c5.markdown(f"""
    <div style='display:flex;align-items:center;gap:6px;margin-top:4px'>
        <div style='flex:1;height:6px;background:#2A3F55;border-radius:3px;overflow:hidden'>
            <div style='width:{b}%;height:100%;background:{bc};border-radius:3px'></div>
        </div>
        <span style='color:{bc};font-weight:700;font-size:12px'>{b}</span>
    </div>""", unsafe_allow_html=True)

    c6.markdown(f"<span class='badge {risk_cls}'>{row['Risiko Keluar']}</span>", unsafe_allow_html=True)

st.divider()

# ── Training Completion ───────────────────────────────────────────────────────
st.markdown("**Status Training per Divisi**")
training_data = {
    "Divisi":     ["Muthawif", "Tour Leader", "Admin", "CS"],
    "Target":     [20, 8, 10, 7],
    "Selesai":    [13, 6, 9, 7],
    "Completion": ["65%", "75%", "90%", "100%"],
}
df_train = pd.DataFrame(training_data)
df_train["% Selesai"] = (df_train["Selesai"] / df_train["Target"] * 100).round(0).astype(int)
st.dataframe(df_train[["Divisi","Target","Selesai","% Selesai"]], use_container_width=True, hide_index=True)
