import json
import os

DATA_DIR = "data"
KEMENKES_FILE = os.path.join(DATA_DIR, "raw_kemenkes_pmt_gizi.json")
PRODUCT_FILE = os.path.join(DATA_DIR, "panduan_protein_hidrolisat.json")
OUTPUT_FILE = os.path.join(DATA_DIR, "knowledge_base_processed.json")

def load_json(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def build_knowledge_base():
    print("=== MENGOLAH DATA KNOWLEDGE BASE GIZIBOT ===")
    
    if not os.path.exists(KEMENKES_FILE) or not os.path.exists(PRODUCT_FILE):
        print("[ERROR] File data mentah tidak ditemukan!")
        return
        
    kemenkes_data = load_json(KEMENKES_FILE)
    product_data = load_json(PRODUCT_FILE)
    
    compiled_knowledge = {
        "metadata": {
            "nama_sistem": "GiziBot Knowledge Base",
            "versi": "1.0.0",
            "sumber_resmi": [
                "Buku Panduan PMT & Stunting Kemenkes RI",
                "Permenkes No 2 Tahun 2020",
                "Spesifikasi Produk Bubuk Protein Hidrolisat Ikan"
            ]
        },
        "konteks_gizi_kemenkes": kemenkes_data.get("topik", []),
        "panduan_produk_protein": product_data
    }
    
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(compiled_knowledge, f, indent=2, ensure_ascii=False)
        
    print(f"[BERHASIL] Knowledge base berhasil dirapikan dan disimpan di: {OUTPUT_FILE}")
    print(f"Total topik gizi Kemenkes : {len(compiled_knowledge['konteks_gizi_kemenkes'])} kategori.")
    print(f"Status Panduan Produk     : Terintegrasi.")

if __name__ == "__main__":
    build_knowledge_base()
