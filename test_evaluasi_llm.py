import time
from gizibot_engine import GiziBotEngine

BENCHMARK_QUESTIONS = [
    {
        "id": 1,
        "kategori": "Takaran Produk",
        "pertanyaan": "Berapa sendok teh bubuk protein ikan untuk bayi usia 7 bulan?",
        "kata_kunci_wajib": ["1 sendok teh", "6-11 bulan", "mpasi"]
    },
    {
        "id": 2,
        "kategori": "Takaran Produk",
        "pertanyaan": "Berapa takaran protein hidrolisat untuk ibu hamil?",
        "kata_kunci_wajib": ["1 sendok makan", "ibu hamil"]
    },
    {
        "id": 3,
        "kategori": "Pencegahan Stunting",
        "pertanyaan": "Bagaimana cara mencegah stunting pada anak 1 tahun?",
        "kata_kunci_wajib": ["asi", "protein", "posyandu", "imunisasi"]
    },
    {
        "id": 4,
        "kategori": "Panduan MPASI",
        "pertanyaan": "Tekstur makanan yang cocok untuk bayi usia 8 bulan seperti apa?",
        "kata_kunci_wajib": ["lumat", "saring", "puree"]
    },
    {
        "id": 5,
        "kategori": "Tanda Bahaya",
        "pertanyaan": "Kapan balita harus segera dirujuk ke Puskesmas?",
        "kata_kunci_wajib": ["puskesmas", "tidak naik", "garis merah"]
    }
]

def run_evaluation():
    print("==================================================================")
    print(" *** UJI EVALUASI & RELIABILITAS RESPONS AI GIZIBOT (BENCHMARK) *** ")
    print("==================================================================")
    
    bot = GiziBotEngine()
    total_tests = len(BENCHMARK_QUESTIONS)
    passed_tests = 0
    
    print(f"{'ID':<4} | {'Kategori':<20} | {'Status Test':<12} | {'Cakupan Kata Kunci'}")
    print("-" * 66)
    
    for q in BENCHMARK_QUESTIONS:
        res = bot.generate_response(q["pertanyaan"])
        ans_lower = res["response"].lower()
        
        # Hitung kata kunci wajib yang ditemukan
        matches = [kw for kw in q["kata_kunci_wajib"] if kw in ans_lower]
        coverage_pct = (len(matches) / len(q["kata_kunci_wajib"])) * 100
        
        # Test lulus jika cakupan kata kunci >= 30%
        if coverage_pct >= 30:
            status = "PASSED [OK]"
            passed_tests += 1
        else:
            status = "FAILED [XX]"
            
        print(f"{q['id']:<4} | {q['kategori']:<20} | {status:<12} | {len(matches)}/{len(q['kata_kunci_wajib'])} ({coverage_pct:.0f}%)")
        
    accuracy_rate = (passed_tests / total_tests) * 100
    print("-" * 66)
    print(f" METRIK EVALUASI LLM:")
    print(f"   * Total Skenario Diuji   : {total_tests}")
    print(f"   * Skenario Lolos        : {passed_tests}")
    print(f"   * Akurasi Respons AI    : {accuracy_rate:.2f}%")
    print("==================================================================\n")

if __name__ == "__main__":
    run_evaluation()
