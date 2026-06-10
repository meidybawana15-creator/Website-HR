# 🕌 HR Digital Metrics Platform
### Perusahaan Travel Umroh & Haji — Kelompok 3

Dashboard HR berbasis data untuk memantau kesiapan SDM, kualitas layanan, dan risiko turnover.

---

## 📁 Struktur File

```
hr_metrics_kelompok3/
├── app.py                    ← Halaman utama (Ringkasan Utama)
├── utils.py                  ← Fungsi & data bersama
├── requirements.txt          ← Library yang dibutuhkan
├── .streamlit/
│   └── config.toml           ← Tema warna (dark navy)
└── pages/
    ├── 1_📝_Input_Data.py     ← Input Data Manual
    ├── 2_✅_Kehadiran.py      ← Kehadiran & Kesiapan SDM
    ├── 3_📈_Performa.py       ← Performa & Beban Kerja
    ├── 4_🌙_Layanan.py        ← Layanan & Kepuasan Jamaah
    └── 5_🔄_Turnover.py       ← Retensi & Analisis Turnover
```

---

## 🚀 Cara Menjalankan Secara Lokal

**1. Install Python** (versi 3.9 ke atas)

**2. Install library yang dibutuhkan:**
```bash
pip install -r requirements.txt
```

**3. Jalankan aplikasi:**
```bash
streamlit run app.py
```

**4. Buka di browser:** `http://localhost:8501`

---

## 🌐 Cara Deploy ke Streamlit Community Cloud (Dapat Link)

1. **Upload ke GitHub:**
   - Buat repository baru di [github.com](https://github.com)
   - Upload semua file ini ke repository tersebut

2. **Deploy di Streamlit Cloud:**
   - Buka [share.streamlit.io](https://share.streamlit.io)
   - Login dengan akun GitHub
   - Klik **"New app"**
   - Pilih repository yang sudah dibuat
   - Pilih file: `app.py`
   - Klik **"Deploy!"**

3. **Selesai!** Kamu akan mendapat link seperti:
   ```
   https://nama-app.streamlit.app
   ```

---

## 📊 Fitur Aplikasi

| Halaman | Fitur |
|---------|-------|
| 📊 Ringkasan Utama | 8 KPI, alert prioritas, 2 grafik |
| 📝 Input Data Manual | Form karyawan, kehadiran, feedback, turnover, CSV |
| ✅ Kehadiran & Kesiapan | Progress bar divisi, tren 6 bulan, tabel karyawan |
| 📈 Performa & Beban | Workload chart, skor performa, training completion |
| 🌙 Layanan & Jamaah | NPS donut chart, tren NPS, keluhan jamaah |
| 🔄 Retensi & Turnover | Tren turnover, analisis risiko, rekomendasi HR |

---

## 🛠️ Tech Stack

- **Python** — bahasa pemrograman utama
- **Streamlit** — framework web app
- **Plotly** — visualisasi grafik interaktif
- **Pandas** — pengolahan data

---

*Dibuat oleh Kelompok 3 — Kinerja · Absensi · Layanan*
