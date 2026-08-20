# GiziBot — Modul AI & Data Research Posyandu

> **Sistem Asisten Pintar Posyandu, Gizi Balita, dan Pencegahan Stunting**  
> Modul AI generatif berbasis Google Gemini API & RAG (Retrieval-Augmented Generation) yang dirancang untuk membantu kader Posyandu dalam edukasi gizi balita, dosis bubuk protein hidrolisat ikan, dan rujukan kesehatan.

---

## Sumber Data Resmi

1. **Kementerian Kesehatan RI (Pedoman PMT Balita 6-59 Bulan)**  
   [Buku Saku Kader Kesehatan Pemberian Makanan Tambahan (PMT) Balita 6-59 Bulan - AyoSehat Kemenkes RI](https://ayosehat.kemkes.go.id/buku-saku-kader-kesehatan-pemberian-makanan-tambahan-pmt-penyuluhan-balita-6-59-bulan)  
   *Fungsi Data: Acuan standar MPASI per kelompok usia, 5 Pilar Pencegahan Stunting, dan Kriteria Tanda Merah KMS untuk Rujukan Puskesmas.*

2. **Peraturan Menteri Kesehatan RI (Permenkes No. 2 Tahun 2020)**  
   [Standar Antropometri Anak Indonesia - Database Hukum BPK RI](https://peraturan.bpk.go.id/Details/152505/permenkes-no-2-tahun-2020)  
   *Fungsi Data: Acuan hukum ambang batas stunting (Z-score <-2 SD) dan gizi buruk (<-3 SD) anak Indonesia.*

3. **Spesifikasi Produk Protein Hidrolisat Ikan (Upcycled Fish Protein)**  
   [Jurnal Riset Pengolahan Hasil Perikanan & KKP RI - Formulasi Hidrolisat Protein Ikan](https://ejournal-balitbang.kkp.go.id/index.php/jpbkp/article/view/9782)  
   *Fungsi Data: Acuan takaran dosis harian (gram/sendok teh) per kelompok usia balita & Ibu Hamil serta petunjuk olahan MPASI.*

---

## Alur Pipeline AI GiziBot

```text
  [Dokumen Acuan Resmi]
  (PMT Kemenkes & Panduan Protein Ikan)
           │
           ▼
[Preprocessing & Context Building] ──> (build_knowledge_base.py)
           │
           ▼
[Knowledge Base Terstruktur] ───────> (data/knowledge_base_processed.json)
           │
           ▼
[User Query + Context Matching] ────> (gizibot_engine.py)
           │
           ▼
[Google Gemini API / Fallback] ─────> (gemini-3.6-flash / Smart Offline Engine)
           │
           ▼
[Penyaringan Guardrail & Respon] ───> REST API (app.py) / Streamlit UI (dashboard.py)
```

---

## Struktur File Modul

| File / Folder | Keterangan |
| :--- | :--- |
| `data/raw_kemenkes_pmt_gizi.json` | Data acuan resmi panduan MPASI, pilar stunting, dan tanda bahaya rujukan Kemenkes RI |
| `data/panduan_protein_hidrolisat.json` | Panduan dosis harian dan olahan bubuk protein hidrolisat ikan per kelompok umur |
| `data/knowledge_base_processed.json` | Knowledge base hasil olahan preprocessing yang dibaca oleh AI Engine |
| `build_knowledge_base.py` | Script preprocessing untuk mengekstrak & menyatukan data menjadi knowledge base |
| `gizibot_engine.py` | Modul utama AI: Orkestrasi Gemini API (`gemini-3.6-flash`), RAG Engine, & Safety Guardrail |
| `test_evaluasi_llm.py` | Script pengujian benchmark akurasi respon AI terhadap pertanyaan standar Posyandu |
| `test_edge_case.py` | Script pengujian kasus batas (input kosong, permintaan obat keras, & gejala medis) |
| `app.py` | REST API Server (FastAPI) menyediakan endpoint `POST /api/chat` untuk tim Web Dev |
| `dashboard.py` | Antarmuka UI Chat interaktif berbasis Streamlit untuk demo live di hadapan penguji |
| `README_HANDOFF_WEBDEV.md` | Panduan langkah demi langkah integrasi API bagi tim Backend & Frontend |

---

## Cara Menjalankan Modul (Reproducibility)

### 1. Install Dependencies
```bash
pip install fastapi uvicorn streamlit google-generativeai requests
```

### 2. Jalankan Preprocessing Data
```bash
python build_knowledge_base.py
```

### 3. Jalankan Pengujian Evaluasi & Reliabilitas AI
```bash
# Uji Akurasi Respon AI (Benchmark)
python test_evaluasi_llm.py

# Uji Kasus Batas & Keamanan (Edge Case)
python test_edge_case.py
```

### 4. Jalankan REST API Server (Untuk Tim Web Dev)
```bash
python app.py
```
*API docs interaktif tersedia di: `http://localhost:8000/docs`*

### 5. Jalankan UI Demo Interaktif (Streamlit)
```bash
streamlit run dashboard.py
```
