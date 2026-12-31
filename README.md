
<div align="center">

# 🌍 Time-Windowed Cloud Data Platform

### Platform Data Engineering Berbasis Cloud untuk Analisis Gempa Bumi

**Merancang, mengimplementasikan, mengevaluasi, dan mempresentasikan platform Data Engineering end-to-end yang terinspirasi dari lingkungan produksi dengan memanfaatkan infrastruktur cloud gratis.**

<p>
  <a href="https://github.com/OnuZoo/Project-Time-Windowed-Cloud-Data-Platform-IPSD">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" alt="GitHub">
  </a>
  <a href="https://time-windowed-cloud-data-platform-akprasad.streamlit.app/">
    <img src="https://img.shields.io/badge/Live-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Dashboard">
  </a>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PySpark-Apache%20Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white" alt="PySpark">
  <img src="https://img.shields.io/badge/Database-PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Cloud-Supabase-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white" alt="Supabase">
</p>

</div>

---

## 📌 Tentang Proyek

**Time-Windowed Cloud Data Platform** merupakan proyek Data Engineering yang berfokus pada pembangunan platform pengolahan dan analisis data gempa bumi secara end-to-end menggunakan infrastruktur berbasis cloud.

Proyek ini dirancang untuk mendemonstrasikan bagaimana data dari sumber eksternal dapat dikumpulkan, diproses, divalidasi, disimpan dalam database cloud, dan disajikan melalui dashboard analitik interaktif.

Dengan memanfaatkan teknologi seperti PySpark, Google Colab, Supabase PostgreSQL, dan Streamlit Community Cloud, platform ini mengimplementasikan alur kerja pengolahan data yang terstruktur tanpa memerlukan infrastruktur server berbayar secara khusus.

Sistem ini tidak hanya berfokus pada pengolahan data, tetapi juga memperhatikan kualitas data, keterlacakan proses, pemantauan eksekusi pipeline, serta penyajian informasi yang mudah dipahami oleh pengguna.

### Tujuan Utama

- Membangun pipeline Data Engineering end-to-end dari sumber data eksternal hingga dashboard analitik.
- Mengimplementasikan pemrosesan data berbasis rentang waktu (*Time-Windowed Processing*).
- Menerapkan proses pembersihan, transformasi, dan validasi data.
- Merancang penyimpanan data analitik menggunakan PostgreSQL.
- Menyediakan mekanisme pencatatan dan pemantauan eksekusi pipeline.
- Mengembangkan dashboard interaktif untuk eksplorasi dan visualisasi data gempa bumi.
- Mendemonstrasikan penerapan teknologi cloud dalam proyek Data Engineering dengan biaya infrastruktur minimal.

---

## 🏗️ Arsitektur Sistem

Platform ini menggunakan arsitektur pipeline yang menghubungkan sumber data eksternal, proses pengolahan data, penyimpanan cloud, dan dashboard analitik.

```mermaid
flowchart TD
    A["Public REST API<br/>Sumber Data Gempa Bumi"]

    B["Google Colab<br/>Lingkungan Pemrosesan"]

    C["PySpark<br/>Data Extraction & Processing"]

    D["Time-Windowed Processing<br/>Pengolahan Berdasarkan Rentang Waktu"]

    E["Data Cleaning & Transformation<br/>Pembersihan dan Transformasi Data"]

    F["Data Quality Validation<br/>Validasi Kualitas Data"]

    G["Supabase PostgreSQL<br/>Cloud Database"]

    H["Fact Earthquake<br/>Data Kejadian Gempa"]

    I["Run Audit & Quarantine<br/>Monitoring dan Data Rejected"]

    J["Streamlit Community Cloud<br/>Dashboard Analitik"]

    K["Interactive Analytics<br/>Grafik · Peta · Data Explorer"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    G --> I
    H --> J
    I --> J
    J --> K

    style A fill:#E3F2FD,stroke:#1976D2,color:#111
    style C fill:#FFF3E0,stroke:#E65100,color:#111
    style G fill:#E8F5E9,stroke:#2E7D32,color:#111
    style J fill:#FCE4EC,stroke:#C2185B,color:#111
```

### Alur Kerja Pipeline

| Tahapan | Komponen | Deskripsi |
|---|---|---|
| 1. Data Ingestion | Public REST API | Mengambil data kejadian gempa bumi dari sumber eksternal |
| 2. Data Extraction | Google Colab | Menjalankan proses pengambilan dan pengolahan data |
| 3. Data Processing | PySpark | Memproses data berdasarkan rentang waktu yang ditentukan |
| 4. Data Transformation | PySpark | Membersihkan dan menstandarkan struktur data |
| 5. Data Validation | Data Quality Gate | Memvalidasi data dan mengidentifikasi data yang tidak memenuhi kriteria |
| 6. Data Storage | Supabase PostgreSQL | Menyimpan data yang telah diproses ke database cloud |
| 7. Data Monitoring | Run Audit | Mencatat status dan statistik eksekusi pipeline |
| 8. Data Visualization | Streamlit | Menampilkan hasil pengolahan dalam dashboard analitik |

---

## ✨ Fitur Utama

### 🔄 Time-Windowed Data Processing

Pemrosesan data dilakukan dengan pendekatan berbasis rentang waktu untuk mengorganisasi data berdasarkan periode tertentu.

Pendekatan ini membantu pengelolaan data secara terstruktur, mendukung pemrosesan per periode, dan menjadi dasar bagi pengembangan pipeline incremental di masa mendatang.

### 🧹 Data Cleaning & Transformation

Proses pembersihan dan transformasi dilakukan untuk meningkatkan konsistensi dan kualitas data sebelum disimpan ke database.

Beberapa aspek validasi data meliputi:

- Identifikasi event ID yang unik.
- Validasi koordinat geografis.
- Validasi nilai magnitudo dan kedalaman.
- Standardisasi timestamp dalam UTC.
- Konsistensi kategori magnitudo dan kedalaman.
- Pemisahan data valid dan data yang ditolak.

### 🗄️ Cloud Database

Platform menggunakan Supabase PostgreSQL sebagai penyimpanan data analitik berbasis cloud.

Database dirancang untuk menyimpan data kejadian gempa bumi, metadata eksekusi pipeline, dan data yang tidak lolos validasi.

### 📊 Interactive Analytics Dashboard

Dashboard berbasis Streamlit menyediakan antarmuka interaktif untuk mengeksplorasi data gempa bumi.

Fitur dashboard meliputi:

- KPI jumlah event yang sesuai filter.
- Total data yang tersimpan dalam database.
- Magnitudo gempa maksimum.
- Jumlah event dengan flag tsunami.
- Tren kejadian gempa harian.
- Distribusi kejadian gempa per jam.
- Distribusi magnitudo.
- Distribusi kedalaman gempa.
- Analisis 10 wilayah dengan jumlah event tertinggi.
- Visualisasi lokasi gempa pada peta dunia.
- Data Explorer untuk pencarian dan eksplorasi data.
- Riwayat eksekusi pipeline.

### 🕒 Pipeline Monitoring & Audit

Sistem menyediakan pencatatan eksekusi pipeline untuk membantu proses monitoring dan evaluasi.

Informasi audit meliputi:

- ID eksekusi pipeline.
- Awal dan akhir rentang waktu pemrosesan.
- Jumlah data mentah.
- Jumlah data bersih.
- Jumlah data yang ditolak.
- Durasi eksekusi.
- Status pipeline.

### ☁️ Cloud-Based Infrastructure

Proyek memanfaatkan layanan cloud untuk mengurangi kebutuhan infrastruktur lokal.

| Komponen | Teknologi |
|---|---|
| Sumber Data | Public REST API |
| Data Processing | PySpark |
| Lingkungan Eksekusi | Google Colab |
| Cloud Database | Supabase PostgreSQL |
| Source Code Management | GitHub |
| Dashboard Framework | Streamlit |
| Dashboard Hosting | Streamlit Community Cloud |

---

## 🧰 Teknologi yang Digunakan

<div align="center">

| Teknologi | Fungsi |
|---|---|
| Python | Bahasa pemrograman utama |
| Apache Spark / PySpark | Pemrosesan dan transformasi data |
| Google Colab | Lingkungan pengembangan dan eksekusi berbasis cloud |
| Public REST API | Sumber data kejadian gempa bumi |
| Pandas | Manipulasi dan analisis data |
| NumPy | Operasi numerik |
| PostgreSQL | Database relasional untuk penyimpanan data analitik |
| Supabase | Infrastruktur database cloud |
| Streamlit | Framework dashboard interaktif |
| Plotly | Visualisasi grafik dan data geografis |
| GitHub | Pengelolaan kode sumber dan dokumentasi |

</div>

---

## 🗃️ Database Design

Database dirancang untuk mendukung penyimpanan data kejadian gempa, pencatatan eksekusi pipeline, serta eksplorasi data analitik.

### Tabel Utama

| Tabel | Deskripsi |
|---|---|
| `fact_earthquake` | Menyimpan data kejadian gempa bumi |
| `run_audit` | Menyimpan metadata dan status eksekusi pipeline |
| `quarantine_earthquake` | Menyimpan data yang ditolak beserta alasan penolakannya |
| `summary_magnitude` | Menyimpan agregasi data berdasarkan kategori magnitudo |
| `summary_depth` | Menyimpan agregasi data berdasarkan kategori kedalaman |
| `summary_hourly` | Menyimpan agregasi data berdasarkan waktu kejadian |
| `summary_region` | Menyimpan agregasi data berdasarkan wilayah |

### Konsep Relasi Data

```mermaid
erDiagram
    RUN_AUDIT ||--o{ FACT_EARTHQUAKE : mencatat
    RUN_AUDIT ||--o{ QUARANTINE_EARTHQUAKE : merekam

    RUN_AUDIT {
        uuid run_id PK
        timestamptz window_start_utc
        timestamptz window_end_utc
        integer raw_count
        integer clean_count
        integer rejected_count
        float execution_duration_sec
        text status
    }

    FACT_EARTHQUAKE {
        text event_id PK
        timestamptz time_utc
        float magnitude
        float depth_km
        float latitude
        float longitude
        text place
        text region
        integer tsunami
        text alert
        text event_type
        uuid run_id FK
    }

    QUARANTINE_EARTHQUAKE {
        uuid run_id FK
        text event_id
        text reject_reason
        jsonb raw_record
    }
```

> Catatan: Diagram menggambarkan konsep hubungan data. Struktur tabel, tipe kolom, dan relasi final mengikuti implementasi pada `SQL.sql`.

---

## 📂 Struktur Repository

```text
Project-Time-Windowed-Cloud-Data-Platform-IPSD/
│
├── notebooks/
│   └── Notebook Data Engineering Pipeline
│       └── Google Colab & PySpark Workflow
│
├── app.py
│   └── Aplikasi Dashboard Analitik Streamlit
│
├── SQL.sql
│   └── Skema Database dan Konfigurasi PostgreSQL
│
├── requirements.txt
│   └── Dependensi Python
│
├── secrets.toml.example
│   └── Contoh Konfigurasi Koneksi Database
│
├── .gitignore
│   └── Aturan File yang Tidak Disertakan ke Git
│
└── README.md
    └── Dokumentasi Proyek
```

---

## 🚀 Instalasi dan Menjalankan Proyek

### Prasyarat

Sebelum menjalankan proyek, pastikan telah tersedia:

- Python 3.x
- Git
- Akun Supabase
- Akun Google untuk Google Colab
- Akses ke Public REST API sumber data gempa bumi

### 1. Clone Repository

```bash
git clone https://github.com/OnuZoo/Project-Time-Windowed-Cloud-Data-Platform-IPSD.git

cd Project-Time-Windowed-Cloud-Data-Platform-IPSD
```

### 2. Membuat Virtual Environment

```bash
python -m venv .venv
```

Aktifkan virtual environment.

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3. Instalasi Dependensi

```bash
pip install -r requirements.txt
```

### 4. Konfigurasi Database Supabase

Buat proyek Supabase dan dapatkan informasi koneksi PostgreSQL melalui pengaturan database.

Buka Supabase SQL Editor, kemudian jalankan isi file:

```text
SQL.sql
```

Langkah ini digunakan untuk menyiapkan struktur database yang dibutuhkan oleh pipeline dan dashboard.

### 5. Konfigurasi Credentials

Buat folder konfigurasi Streamlit:

```bash
mkdir .streamlit
```

Salin file konfigurasi contoh:

```bash
cp secrets.toml.example .streamlit/secrets.toml
```

Pada Windows, file tersebut dapat disalin secara manual.

Edit file `.streamlit/secrets.toml` dan sesuaikan dengan koneksi database:

```toml
SUPABASE_DB_URL = "postgresql://USER:PASSWORD@HOST:5432/postgres"
```

Ganti nilai `USER`, `PASSWORD`, dan `HOST` dengan informasi koneksi database milikmu.

**Penting:** Jangan pernah mengunggah file credentials atau password database ke repository publik.

### 6. Menjalankan Dashboard

```bash
streamlit run app.py
```

Dashboard dapat diakses melalui browser pada alamat:

```text
http://localhost:8501
```

Jika konfigurasi database belum tersedia, dashboard akan menampilkan data demonstrasi sintetis.

---

## 📈 Dashboard Preview

Dashboard menyediakan beberapa tampilan analitik untuk mengeksplorasi data kejadian gempa bumi.

| Bagian Dashboard | Fungsi |
|---|---|
| KPI Overview | Menampilkan jumlah event, magnitudo maksimum, dan flag tsunami |
| Grafik | Menampilkan tren harian, distribusi per jam, magnitudo, dan kedalaman |
| Peta | Memvisualisasikan lokasi kejadian gempa secara geografis |
| Data Explorer | Menyediakan pencarian dan eksplorasi data event |
| Riwayat Run | Menampilkan catatan eksekusi pipeline |

### Live Dashboard

🚀 **[Buka Dashboard Time-Windowed Cloud Data Platform](https://time-windowed-cloud-data-platform-akprasad.streamlit.app/)**

---

## 🔐 Keamanan dan Integritas Data

Keamanan dan integritas data menjadi bagian penting dalam pengembangan platform.

Beberapa mekanisme yang diterapkan meliputi:

- Penggunaan PostgreSQL constraints untuk menjaga validitas data.
- Primary key untuk menjaga keunikan identitas event.
- Foreign key untuk menjaga keterkaitan data dengan eksekusi pipeline.
- Penyimpanan data yang ditolak melalui mekanisme quarantine.
- Pengaturan Row Level Security (RLS) pada tabel database.
- Penggunaan konfigurasi credentials untuk koneksi database.
- Pengecualian file sensitif dari source code management.

Dashboard mengakses database menggunakan konfigurasi koneksi yang telah disediakan, sehingga credentials tidak perlu ditampilkan dalam antarmuka pengguna.

---

## 🎓 Konteks Akademik

Proyek ini dikembangkan dalam konteks pembelajaran Information Processing and System Design (IPSD).

Implementasi proyek mencakup penerapan konsep Data Engineering melalui proses:

- Data Ingestion
- Data Extraction
- Data Processing
- Data Cleaning
- Data Transformation
- Data Validation
- Data Storage
- Data Monitoring
- Data Visualization

Proyek ini bertujuan untuk menghubungkan konsep teoritis Data Engineering dengan implementasi praktis menggunakan teknologi cloud dan open-source.

---

## 🔮 Pengembangan Selanjutnya

Beberapa potensi pengembangan yang dapat dilakukan pada platform ini meliputi:

- Otomatisasi penjadwalan pipeline.
- Implementasi incremental ingestion dan deduplikasi.
- Mekanisme retry dan recovery pipeline.
- Peningkatan sistem pelaporan kualitas data.
- Pengembangan dashboard analitik yang lebih luas.
- Penambahan visualisasi temporal dan geografis.
- Implementasi pengujian otomatis pipeline.
- Pengembangan monitoring operasional.
- Optimasi pemrosesan untuk dataset berukuran lebih besar.

---

## 👥 Kontributor

Dikembangkan oleh **Tim OnuZoo**

GitHub Organization:

[OnuZoo](https://github.com/OnuZoo)

Repository Proyek:

[Project Time-Windowed Cloud Data Platform - IPSD](https://github.com/OnuZoo/Project-Time-Windowed-Cloud-Data-Platform-IPSD)

---

## 📄 Lisensi

Proyek ini dikembangkan untuk keperluan pembelajaran, penelitian, dan demonstrasi implementasi Data Engineering.

Silakan merujuk pada informasi lisensi di repository sebelum menggunakan atau mendistribusikan ulang source code proyek.

---

<div align="center">

### ☁️ Cloud Technology · 📊 Data Engineering · 🐍 Python

**Mengubah data mentah menjadi informasi yang bermakna.**

</div>
