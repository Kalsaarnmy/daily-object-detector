# README.id

# 🤖 Daily Object Detector AI

**Deteksi objek sehari-hari secara real-time dengan YOLOv8, disimpan ke SQLite, dan dianalisis lewat dashboard Streamlit.**

[🇬🇧 Read in English](README.md)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-111F68)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

![Demo: deteksi langsung dari webcam](assets/demo_detection.jpg)

*Frame hasil fitur screenshot bukti: bounding box, label kelas, skor confidence, dan FPS real-time.*

---

## Latar belakang

Aku ingin membuat proyek computer vision yang lengkap dari awal sampai akhir, bukan sekadar "jalankan model di webcam". Hasil deteksi **difilter, dihitung, disimpan, divisualisasikan, dan diambil sebagai bukti (screenshot)** sehingga datanya bisa dianalisis setelahnya.

## Fitur

- **Deteksi webcam real-time** dengan model YOLOv8 Nano (kelas COCO)
- **Filter kelas + threshold confidence** yang bisa diatur (10 objek sehari-hari, confidence ≥ 0.50)
- **Penghitungan objek per frame** yang tampil langsung di UI
- **Riwayat deteksi di SQLite** (waktu, kelas, confidence)
- **Screenshot bukti yang cerdas**: frame beranotasi disimpan per kelas dengan cooldown 5 detik supaya folder tidak penuh
- **Dashboard Streamlit multi-halaman**: live view, analytics, tabel riwayat
- **Overlay FPS** untuk memantau performa real-time

## Teknologi

| Bagian | Tools |
|---|---|
| Deteksi | Ultralytics YOLOv8n (PyTorch) |
| Video I/O | OpenCV |
| Dashboard | Streamlit, pandas |
| Penyimpanan | SQLite (`sqlite3`) |
| Testing | pytest |

## Cara kerja

```mermaid
flowchart LR
    A[Webcam] -->|frame| B[OpenCV capture]
    B --> C[Inferensi YOLOv8n]
    C --> D{Filter:<br/>kelas target DAN<br/>confidence ≥ 0.50}
    D -->|lolos| E[(SQLite<br/>detection_history.db)]
    D -->|lolos| F[Screenshot bukti<br/>cooldown 5 dtk per kelas]
    D -->|lolos| G[Penghitung objek live]
    C -->|frame beranotasi + FPS| H[Halaman Live Streamlit]
    E --> I[Halaman Analytics / History / Home]
```

## Struktur proyek

```
daily-object-detector/
├── app_opencv.py              # Versi jendela OpenCV mandiri (tekan q untuk keluar)
├── dashboard/
│   ├── home.py                # Entry point utama: metrik ringkasan + bar chart
│   ├── streamlit_app.py       # Alternatif ringkasan satu halaman + export CSV
│   └── pages/
│       ├── 1_Live_Detection.py  # Stream webcam, deteksi, simpan DB, screenshot
│       ├── 2_Analytics.py       # Distribusi, tren confidence, timeline
│       ├── 3_History.py         # Tabel riwayat lengkap
│       └── 4_Settings.py        # Info model/threshold (hanya baca)
├── detector/
│   ├── yolo_detector.py       # Wrapper YOLO: inferensi + filter
│   └── object_filter.py       # TARGET_OBJECTS dan CONFIDENCE_THRESHOLD
├── database/
│   ├── database.py            # Helper SQLite (auto-init, insert thread-safe)
│   └── check_database.py      # Cetak semua baris yang tersimpan
├── utils/
│   ├── counter.py             # Penghitung objek
│   └── screenshot.py          # Penyimpan screenshot bukti
├── tests/                     # Unit test pytest
├── sample_data/               # Contoh output (CSV)
├── assets/                    # Gambar untuk README
└── requirements.txt
```

## Cara menjalankan

> Dikembangkan dan dites di **Windows** dengan **Python 3.14**. Butuh webcam untuk deteksi langsung.

```bash
# 1. Clone
git clone https://github.com/Kalsaarnmy/daily-object-detector.git
cd daily-object-detector

# 2. Buat virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS

# 3. Install dependency
pip install -r requirements.txt

# 4. Jalankan dashboard (dari folder root proyek)
streamlit run dashboard/home.py
```

Saat pertama dijalankan, `yolov8n.pt` (~6 MB) akan diunduh otomatis.

Database SQLite dibuat otomatis saat aplikasi pertama dijalankan, jadi halaman mana pun boleh dibuka lebih dulu. Klik **▶ Start Camera** di halaman **Live Detection** untuk mulai mengumpulkan data.

Mau versi jendela OpenCV biasa tanpa dashboard?

```bash
python app_opencv.py
```

### Menjalankan test

```bash
pip install pytest
pytest
```

## Contoh output

**Baris database** (`sample_data/sample_detections.csv`, sampel 100 baris):

```csv
id,timestamp,object_name,confidence
252,2026-08-22 14:45:23,person,0.9102
340,2026-08-22 14:45:27,bottle,0.6015
567,2026-08-22 14:51:48,person,0.8865
```

**Ringkasan pemakaian nyata** dari percobaan penulis (22 Agu – 3 Nov 2026):

| Metrik | Nilai |
|---|---|
| Total deteksi tercatat | 15.150 |
| Rata-rata confidence | 0,78 |
| Kelas terbanyak | `person` (12.536 · 82,7 %) |
| Kelas lain yang terdeteksi | bottle, cell phone, chair, cup, laptop, handbag |

![Deteksi per kelas](assets/object_distribution.png)

## Konfigurasi

| Apa | Di mana | Default |
|---|---|---|
| Kelas yang dicatat | `TARGET_OBJECTS` di `detector/object_filter.py` | person, laptop, cell phone, bottle, backpack, keyboard, mouse, chair, cup, handbag |
| Threshold confidence | `CONFIDENCE_THRESHOLD` di `detector/object_filter.py` | `0.5` |
| Cooldown screenshot | `SCREENSHOT_COOLDOWN` di `dashboard/pages/1_Live_Detection.py` | `5` detik |
| Model | `detector/yolo_detector.py` | `yolov8n.pt` |

**Skema database**

```sql
CREATE TABLE detections (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp   TEXT,
    object_name TEXT,
    confidence  REAL
);
```

## Catatan desain & keterbatasan

Aku lebih suka jujur soal apa yang bisa dan belum bisa dilakukan proyek ini:

- **Filter hanya berlaku untuk pencatatan, penghitungan, dan screenshot, bukan untuk gambar kotaknya.** Frame beranotasi menampilkan semua box dari YOLO (misalnya `tv 0.73` dan `chair 0.49` di gambar demo), tetapi yang disimpan hanya kelas target dengan confidence ≥ 0.50.
- **Baris data adalah deteksi per frame, bukan jumlah objek unik.** Satu orang yang berdiri 10 detik di depan kamera menghasilkan banyak baris. Itulah sebabnya `person` mendominasi data sampel. Object tracking (mis. ByteTrack) bisa memberi hitungan objek unik.
- **Setup kamera berorientasi Windows:** dashboard membuka kamera dengan `cv2.CAP_DSHOW`. Di Linux/macOS, ganti baris itu di `dashboard/pages/1_Live_Detection.py` menjadi `cv2.VideoCapture(0)`.
- **Halaman Settings hanya informasi.** Nilainya ditulis di kode, belum bisa diubah lewat UI.
- **Performa tergantung hardware.** Frame demo berjalan sekitar 5 FPS di perangkat penulis.

## Roadmap

- [ ] Object tracking untuk hitungan objek unik
- [ ] Halaman Settings yang bisa diedit (kelas, threshold, cooldown)
- [x] Buat database otomatis di semua halaman
- [ ] Docker image
- [ ] Export / aturan alert (mis. notifikasi saat kelas tertentu muncul)

## Penulis

**Inanda Kalsa** · GitHub: [@Kalsaarnmy](https://github.com/Kalsaarnmy)

## Lisensi

Dirilis di bawah [MIT License](LICENSE).
