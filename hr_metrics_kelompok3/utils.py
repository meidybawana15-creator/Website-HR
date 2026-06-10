import pandas as pd
import streamlit as st
import plotly.graph_objects as go

# ===== WARNA =====
GOLD   = "#F5A623"
TEAL   = "#00C9A7"
RED    = "#E74C3C"
BLUE   = "#4B9FE1"
PURPLE = "#A78BFA"
MUTED  = "#8BA3BC"
BORDER = "#2A3F55"
CARD   = "#1E3045"
TEXT   = "#E8EDF2"

DIVISI_LIST = ["Muthawif", "Tour Leader", "Admin", "Customer Service"]

# ===== INIT DATA =====
def init_data():
    if "df_karyawan" not in st.session_state:
        st.session_state.df_karyawan = pd.DataFrame({
            "ID":           ["EMP-001","EMP-002","EMP-003","EMP-004","EMP-005","EMP-006"],
            "Nama":         ["Ahmad Fauzi","Siti Rahayu","Budi Santoso","Dewi Lestari","Hasan Basri","Nur Halimah"],
            "Divisi":       ["Muthawif","Tour Leader","Admin","CS","Muthawif","Admin"],
            "Masa Kerja":   [3.0, 5.0, 1.0, 2.0, 4.0, 0.5],
            "Kesiapan":     ["Siap","Siap","N/A","N/A","Siap","N/A"],
            "Absensi (%)":  [95, 92, 78, 85, 90, 65],
            "Beban Kerja":  [80, 75, 95, 88, 70, 98],
            "Performa":     [88, 91, 72, 79, 85, 65],
            "Risiko Keluar":["Rendah","Rendah","Tinggi","Sedang","Rendah","Tinggi"],
        })

    if "df_attendance" not in st.session_state:
        st.session_state.df_attendance = pd.DataFrame({
            "Bulan":       ["Jan","Feb","Mar","Apr","Mei","Jun"],
            "Muthawif":    [92, 88, 85, 87, 90, 87],
            "Tour Leader": [95, 92, 90, 88, 93, 91],
            "Admin":       [88, 85, 87, 90, 92, 88],
            "CS":          [90, 87, 84, 86, 89, 85],
        })

    if "df_turnover" not in st.session_state:
        st.session_state.df_turnover = pd.DataFrame({
            "Bulan":  ["Jan","Feb","Mar","Apr","Mei","Jun"],
            "Keluar": [1, 2, 1, 3, 1, 2],
            "Masuk":  [2, 1, 3, 1, 2, 2],
            "Rate (%)": [2.2, 4.4, 2.2, 6.7, 2.2, 4.4],
        })

    if "df_feedback" not in st.session_state:
        st.session_state.df_feedback = pd.DataFrame({
            "Jamaah": ["Bapak Suryadi","Ibu Fatimah","Bapak Hendra","Ibu Salmah","Bapak Andi"],
            "Keluhan": [
                "Kamar hotel tidak sesuai spesifikasi",
                "Jadwal keberangkatan tidak diinformasikan tepat waktu",
                "Muthawif tidak responsif saat tawaf",
                "Dokumen visa terlambat diproses",
                "Transportasi bandara terlambat",
            ],
            "Status": ["Proses","Selesai","Proses","Proses","Selesai"],
            "NPS":    ["Detractor","Passive","Detractor","Passive","Promoter"],
        })

    if "df_kehadiran" not in st.session_state:
        st.session_state.df_kehadiran = pd.DataFrame(
            columns=["ID","Tanggal","Status","Keterangan"]
        )

# ===== CSS =====
def inject_css():
    st.markdown(f"""
    <style>
    [data-testid="stSidebar"] {{ background-color: #162436 !important; }}
    [data-testid="metric-container"] {{
        background: {CARD};
        border: 1px solid {BORDER};
        border-radius: 10px;
        padding: 16px !important;
    }}
    [data-testid="stMetricValue"] {{
        font-size: 26px !important;
        font-weight: 700 !important;
    }}
    .alert-kritis {{
        background: rgba(231,76,60,0.15);
        border-left: 4px solid {RED};
        padding: 10px 14px;
        border-radius: 6px;
        margin-bottom: 8px;
        color: {RED};
        font-size: 13px;
    }}
    .alert-perhatian {{
        background: rgba(245,166,35,0.15);
        border-left: 4px solid {GOLD};
        padding: 10px 14px;
        border-radius: 6px;
        margin-bottom: 8px;
        color: {GOLD};
        font-size: 13px;
    }}
    .badge {{
        padding: 3px 10px; border-radius: 12px;
        font-size: 12px; font-weight: 600;
    }}
    .badge-aman     {{ background:rgba(0,201,167,.2);  color:{TEAL}; }}
    .badge-perhatian{{ background:rgba(245,166,35,.2); color:{GOLD}; }}
    .badge-kritis   {{ background:rgba(231,76,60,.2);  color:{RED};  }}
    #MainMenu {{visibility:hidden;}} footer {{visibility:hidden;}} header {{visibility:hidden;}}
    </style>
    """, unsafe_allow_html=True)

# ===== SIDEBAR BRAND =====
def sidebar_brand():
    st.sidebar.markdown(f"""
    <div style="padding:10px 0 15px 0;border-bottom:1px solid {BORDER};margin-bottom:10px">
        <div style="font-size:9px;letter-spacing:1.5px;color:{MUTED};text-transform:uppercase">Wifa Tour & Travel</div>
        <div style="font-size:18px;font-weight:700;color:{GOLD};margin-top:3px">🕌 HR Metrics</div>
        <div style="font-size:11px;color:{MUTED}">Kelompok 3 · Umroh & Haji</div>
    </div>
    """, unsafe_allow_html=True)
    st.sidebar.caption("Kinerja · Absensi · Layanan")

# ===== PLOTLY LAYOUT =====
def chart_layout(height=300, show_legend=True):
    return dict(
        template="plotly_dark",
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        height=height,
        margin=dict(l=10, r=10, t=10, b=10),
        font=dict(size=11, color=MUTED),
        xaxis=dict(gridcolor=BORDER, linecolor=BORDER, zeroline=False),
        yaxis=dict(gridcolor=BORDER, linecolor=BORDER, zeroline=False),
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
            font=dict(size=10)
        ) if show_legend else dict(visible=False),
    )

# ===== STATUS HELPER =====
def get_status_badge(value, good, warn, inverse=False):
    if inverse:
        label = "Aman" if value <= warn else ("Perhatian" if value <= good else "Kritis")
    else:
        label = "Aman" if value >= good else ("Perhatian" if value >= warn else "Kritis")
    cls = {"Aman":"badge-aman","Perhatian":"badge-perhatian","Kritis":"badge-kritis"}[label]
    return f'<span class="badge {cls}">{label}</span>'
