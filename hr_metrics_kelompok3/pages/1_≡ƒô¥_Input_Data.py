import streamlit as st
import pandas as pd
from datetime import date
from utils import init_data, inject_css, sidebar_brand, DIVISI_LIST

st.set_page_config(page_title="Input Data | HR Metrics", page_icon="📝", layout="wide")
init_data()
inject_css()
sidebar_brand()

st.title("📝 Input Data Manual")
st.caption("Gunakan formulir di bawah ini untuk menambahkan data secara manual, atau unggah/unduh via CSV.")

tab_kar, tab_had, tab_fb, tab_tv, tab_csv = st.tabs([
    "👤 Karyawan", "📅 Kehadiran", "💬 Feedback", "📤 Turnover", "📁 Ekspor/Impor CSV"
])

# ── Tab 1: Karyawan ───────────────────────────────────────────────────────────
with tab_kar:
    st.subheader("Input Data Karyawan")
    with st.form("form_karyawan"):
        c1, c2 = st.columns(2)
        with c1:
            emp_id    = st.text_input("ID Karyawan (contoh: EMP-001)")
            emp_nama  = st.text_input("Nama Karyawan")
            emp_div   = st.selectbox("Divisi", DIVISI_LIST)
            emp_masa  = st.number_input("Masa Kerja (Tahun)", min_value=0.0, step=0.5, format="%.1f")
        with c2:
            emp_siap  = st.selectbox("Kesiapan Lapangan (Muthawif/TL)", ["N/A", "Siap", "Tidak Siap", "Dalam Proses"])
            emp_abs   = st.number_input("Absensi Bulan Lalu (%)", min_value=0, max_value=100, value=100)
            emp_beban = st.number_input("Indeks Beban Kerja (0–100)", min_value=0, max_value=100, value=80)
            emp_perf  = st.number_input("Skor Performa (0–100)", min_value=0, max_value=100, value=85)

        saved = st.form_submit_button("💾 Simpan Data Karyawan", use_container_width=True)
        if saved:
            if not emp_id or not emp_nama:
                st.error("ID dan Nama Karyawan wajib diisi!")
            elif emp_id in st.session_state.df_karyawan["ID"].values:
                st.warning(f"ID {emp_id} sudah ada. Gunakan ID yang berbeda.")
            else:
                risiko = "Tinggi" if (emp_abs < 75 or emp_beban > 90) else \
                         "Sedang" if (emp_abs < 85 or emp_beban > 80) else "Rendah"
                new_row = pd.DataFrame([{
                    "ID": emp_id, "Nama": emp_nama, "Divisi": emp_div,
                    "Masa Kerja": emp_masa, "Kesiapan": emp_siap,
                    "Absensi (%)": emp_abs, "Beban Kerja": emp_beban,
                    "Performa": emp_perf, "Risiko Keluar": risiko,
                }])
                st.session_state.df_karyawan = pd.concat(
                    [st.session_state.df_karyawan, new_row], ignore_index=True
                )
                st.success(f"✅ Data karyawan **{emp_nama}** berhasil disimpan!")

    st.divider()
    st.markdown("**Data Karyawan Tersimpan**")
    st.dataframe(st.session_state.df_karyawan, use_container_width=True, hide_index=True)

# ── Tab 2: Kehadiran ──────────────────────────────────────────────────────────
with tab_had:
    st.subheader("Input Data Kehadiran")
    with st.form("form_kehadiran"):
        c1, c2 = st.columns(2)
        with c1:
            had_id     = st.text_input("ID Karyawan")
            had_tgl    = st.date_input("Tanggal", value=date.today())
        with c2:
            had_status = st.selectbox("Status Kehadiran", ["Hadir", "Izin", "Sakit", "Alpha", "Lembur"])
            had_ket    = st.text_input("Keterangan (opsional)")

        saved_had = st.form_submit_button("💾 Simpan Data Kehadiran", use_container_width=True)
        if saved_had:
            if not had_id:
                st.error("ID Karyawan wajib diisi!")
            else:
                new_row = pd.DataFrame([{
                    "ID": had_id, "Tanggal": str(had_tgl),
                    "Status": had_status, "Keterangan": had_ket
                }])
                st.session_state.df_kehadiran = pd.concat(
                    [st.session_state.df_kehadiran, new_row], ignore_index=True
                )
                st.success(f"✅ Data kehadiran karyawan **{had_id}** berhasil disimpan!")

    if not st.session_state.df_kehadiran.empty:
        st.divider()
        st.markdown("**Data Kehadiran Tersimpan**")
        st.dataframe(st.session_state.df_kehadiran, use_container_width=True, hide_index=True)

# ── Tab 3: Feedback ───────────────────────────────────────────────────────────
with tab_fb:
    st.subheader("Input Feedback Jamaah")
    with st.form("form_feedback"):
        c1, c2 = st.columns(2)
        with c1:
            fb_id    = st.text_input("ID Paket (contoh: PKT-001)")
            fb_nama  = st.text_input("Nama Jamaah")
            fb_tgl   = st.date_input("Tanggal Feedback", value=date.today())
        with c2:
            fb_nps   = st.selectbox("Kategori NPS", ["Promoter (9–10)", "Passive (7–8)", "Detractor (0–6)"])
            fb_score = st.slider("Skor Kepuasan (1–5)", min_value=1, max_value=5, value=4)
            fb_status = st.selectbox("Status", ["Proses", "Selesai"])
        fb_kel = st.text_area("Komentar / Keluhan", height=80)

        saved_fb = st.form_submit_button("💾 Simpan Feedback", use_container_width=True)
        if saved_fb:
            nps_label = fb_nps.split()[0]
            new_row = pd.DataFrame([{
                "Jamaah": fb_nama, "Keluhan": fb_kel,
                "Status": fb_status, "NPS": nps_label
            }])
            st.session_state.df_feedback = pd.concat(
                [st.session_state.df_feedback, new_row], ignore_index=True
            )
            st.success(f"✅ Feedback dari **{fb_nama}** berhasil disimpan!")

    st.divider()
    st.markdown("**Data Feedback Tersimpan**")
    st.dataframe(st.session_state.df_feedback, use_container_width=True, hide_index=True)

# ── Tab 4: Turnover ───────────────────────────────────────────────────────────
with tab_tv:
    st.subheader("Input Data Turnover")
    with st.form("form_turnover"):
        c1, c2 = st.columns(2)
        with c1:
            tv_id    = st.text_input("ID Karyawan")
            tv_tgl   = st.date_input("Tanggal Keluar", value=date.today())
        with c2:
            tv_alasan = st.selectbox("Alasan Keluar", [
                "Mengundurkan diri", "PHK", "Kontrak habis", "Pensiun", "Lainnya"
            ])
            tv_enps  = st.number_input("Skor eNPS Terakhir (-100 s/d 100)", min_value=-100, max_value=100, value=0)

        saved_tv = st.form_submit_button("💾 Simpan Data Turnover", use_container_width=True)
        if saved_tv:
            if not tv_id:
                st.error("ID Karyawan wajib diisi!")
            else:
                st.success(f"✅ Data turnover karyawan **{tv_id}** berhasil disimpan!")

# ── Tab 5: CSV ────────────────────────────────────────────────────────────────
with tab_csv:
    st.subheader("Ekspor & Impor Data via CSV")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown("**📥 Ekspor Data**")
        df_exp = st.session_state.df_karyawan
        csv_bytes = df_exp.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Unduh Data Karyawan (CSV)",
            data=csv_bytes,
            file_name="data_karyawan.csv",
            mime="text/csv",
            use_container_width=True,
        )
        df_exp2 = st.session_state.df_feedback
        csv_bytes2 = df_exp2.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Unduh Data Feedback (CSV)",
            data=csv_bytes2,
            file_name="data_feedback.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with c2:
        st.markdown("**📤 Impor Data**")
        uploaded = st.file_uploader("Unggah file CSV karyawan", type=["csv"])
        if uploaded:
            try:
                df_up = pd.read_csv(uploaded)
                st.success(f"✅ Berhasil mengimpor {len(df_up)} baris data!")
                st.session_state.df_karyawan = df_up
                st.dataframe(df_up.head(), use_container_width=True)
            except Exception as e:
                st.error(f"Gagal membaca file: {e}")
