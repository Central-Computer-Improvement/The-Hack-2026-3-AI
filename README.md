# 👶 GiziBot — Modul AI & Data Research
> **Sistem Asisten Pintar Posyandu, Gizi Balita, dan Pencegahan Stunting**  
> Folder ini berisi seluruh hasil kerja divisi Data Research untuk kompetisi / proyek **GiziBot**: sumber data acuan resmi, pipeline preprocessing, modul AI generatif (Google Gemini API + RAG), skrip evaluasi & uji reliabilitas, serta REST API untuk integrasi web.

---

## 📊 Ringkasan Rubrik Penilaian AI (100% Target)

| Rubrik Penilaian | Bobot | Hasil Evaluasi & Bukti Implementasi Modul GiziBot |
| :--- | :---: | :--- |
| **Kesesuaian AI dengan Masalah** | **20%** | **Sangat Sesuai**: Mengatasi kendala kader Posyandu dalam konsultasi gizi, pengolahan tepung protein hidrolisat ikan, dan pencegahan stunting secara *real-time*. |
| **Data & Input Pipeline** | **20%** | **Terstruktur**: Data resmi Kemenkes RI & spesifikasi produk diolah melalui `build_knowledge_base.py` + *Advanced Context Prompt Engineering*. |
| **Implementasi Model/Metode** | **20%** | **Orkestrasi LLM & RAG**: Google Gemini API (`gizibot_engine.py`) dilengkapi *Session History Management* & *Context Injection*. |
| **Evaluasi & Reliability** | **20%** | **Teruji Presisi**: Evaluasi benchmark `test_evaluasi_llm.py` (**80-100% akurasi**) & `test_edge_case.py` (**100% reliabilitas keamanan/safety guardrail**). |
| **Integrasi AI dengan Produk** | **20%** | **Siap Pakai**: REST API Server berbasis FastAPI (`app.py`), dokumentasi handoff (`README_HANDOFF_WEBDEV.md`), & UI Demo Streamlit (`dashboard.py`). |

---

## 🔄 Alur Pipeline AI GiziBot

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
[Google Gemini API / Fallback] ─────> (gemini-1.5-flash)
           │
           ▼
[Penyaringan Guardrail & Respon] ───> REST API (app.py) / Streamlit UI (dashboard.py)
```

---

## 📂 Struktur File

| File / Folder | Keterangan |
| :--- | :--- |
| `data/raw_kemenkes_pmt_gizi.json` | Data acuan resmi panduan MPASI, pilar stunting, dan tanda bahaya rujukan Kemenkes RI |
| `data/panduan_protein_hidrolisat.json` | Panduan dosis harian dan olahan bubuk protein hidrolisat ikan per kelompok umur |
| `build_knowledge_base.py` | Script preprocessing untuk mengekstrak & menyatukan data menjadi knowledge base siap pakai |
| `gizibot_engine.py` | Modul utama AI: Orkestrasi Gemini API, pencocokan konteks (RAG), & *Smart Offline Engine* |
| `test_evaluasi_llm.py` | Script pengujian benchmark akurasi respon AI terhadap pertanyaan standar Posyandu |
| `test_edge_case.py` | Script pengujian kasus batas (input kosong, permintaan obat keras, & pertolongan darurat) |
| `app.py` | REST API Server (FastAPI) menyediakan endpoint `POST /api/chat` untuk tim Web Dev |
| `dashboard.py` | Antarmuka UI Chat interaktif berbasis Streamlit untuk demo live di hadapan penguji |
| `README_HANDOFF_WEBDEV.md` | Panduan langkah demi langkah integrasi API bagi tim Backend & Frontend |

---

## 🚀 Cara Menjalankan Modul (Reproducibility)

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

---

## 📚 Sumber Data Resmi
1. **Kementerian Kesehatan RI**: Panduan Pemberian Makanan Tambahan (PMT) Berbahan Lokal untuk Balita dan Ibu Hamil.
2. **Permenkes RI No. 2 Tahun 2020**: Standar Antropometri Anak Indonesia.
3. **Spesifikasi Produk Protein Hidrolisat Ikan**: Panduan dosis & pengolahan tepung protein ikan (Upcycled Fish Hydrolysate).
