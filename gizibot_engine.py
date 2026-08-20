import json
import os
import re

try:
    import google.generativeai as genai
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False

KNOWLEDGE_FILE = os.path.join("data", "knowledge_base_processed.json")

SYSTEM_INSTRUCTION = """
Kamu adalah GiziBot, Asisten AI Pakar Gizi Anak dan Pencegahan Stunting resmi untuk Kader Posyandu Indonesia.
Tugas utamamu adalah memberikan panduan gizi balita, saran MPASI, pencegahan stunting, serta petunjuk penggunaan produk Bubuk Protein Hidrolisat Ikan secara presisi, ramah, dan solutif.

Pedoman Respon:
1. GUNAKAN BAHASA INDONESIA yang hangat, jelas, dan mudah dipahami kader Posyandu.
2. SELALU PRIORITASKAN keselamatan gizi anak berdasarkan panduan resmi Kemenkes RI dan spesifikasi produk protein hidrolisat ikan yang diberikan di konteks.
3. JIKA USER BERTANYA DOSIS PROTEIN IKAN, berikan takaran yang tepat sesuai kelompok usianya (6-11 bulan: 1 sdt; 12-23 bulan: 1.5-2 sdt; 24-59 bulan: 2-3 sdt; Ibu Hamil: 1 sdm).
4. JIKA TERJADI KONDISI DARURAT MEDIS (anak tidak naik BB 2 bulan berturut-turut, garis merah KMS, gizi buruk, diare parah), SARANKAN SEGERA MERUJUK ANAK KE PUSKESMAS ATAU DOKTER SPESIALIS ANAK.
5. JANGAN PERNAH memberikan resep obat keras medis. Selalu berikan disclaimer keselamatan.
"""

class GiziBotEngine:
    def __init__(self, api_key= None, model_name="gemini-3.6-flash"):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        self.model_name = model_name
        self.knowledge_base = self._load_knowledge_base()
        self.chat_sessions = {} 
        
        if self.api_key and HAS_GENAI:
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel(
                    model_name=self.model_name,
                    system_instruction=SYSTEM_INSTRUCTION
                )
                self.is_connected = True
                print(f"[GiziBot] Berhasil terhubung ke Google Gemini API ({self.model_name})")
            except Exception as e:
                print(f"[GiziBot WARNING] Gagal konfigurasi Gemini API: {e}. Menggunakan mode simulasi.")
                self.is_connected = False
        else:
            print("[GiziBot NOTICE] GEMINI_API_KEY tidak ditemukan atau SDK belum terpasang. Berjalan dalam mode Simulasi/Fallback.")
            self.is_connected = False

    def _load_knowledge_base(self):
        if os.path.exists(KNOWLEDGE_FILE):
            try:
                with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                print(f"[ERROR] Gagal membaca knowledge base: {e}")
        return {}

    def _retrieve_relevant_context(self, query):
        """Mengambil potongan konteks gizi yang paling relevan dari knowledge base."""
        query_lower = query.lower()
        context_snippets = []
        
        # 1. Cek produk protein hidrolisat ikan
        prod = self.knowledge_base.get("panduan_produk_protein", {})
        if any(w in query_lower for w in ["dosis", "takaran", "cara", "olahan", "protein", "ikan", "hidrolisat", "pakai", "campur"]):
            dosages = prod.get("dosis_dan_takaran_harian", [])
            for d in dosages:
                context_snippets.append(f"- Usia {d['kelompok_usia']}: Takaran {d['takaran_harian']}. Cara: {d['cara_penyajian']}")
        
        # 2. Cek MPASI & Kemenkes
        topik_list = self.knowledge_base.get("konteks_gizi_kemenkes", [])
        for t in topik_list:
            kat = t.get("kategori", "").lower()
            if "mpasi" in query_lower and "mpasi" in kat:
                for k in t.get("kelompok_usia", []):
                    context_snippets.append(f"- MPASI Usia {k['usia']}: Tekstur '{k['tekstur']}', Porsi: {k['porsi']}, Fokus: {k['fokus_gizi']}")
            elif "stunting" in query_lower and "stunting" in kat:
                context_snippets.append(f"- Pilar Stunting: {'; '.join(t.get('pilar_pencegahan', []))}")
            elif any(w in query_lower for w in ["rujuk", "bahaya", "sakit", "merah", "kms"]) and "tanda bahaya" in kat:
                context_snippets.append(f"- Tanda Rujukan Puskesmas: {'; '.join(t.get('gejala_rujukan', []))}")

        if not context_snippets:
            # Context default
            context_snippets.append("Panduan umum: Prioritaskan protein hewani (ikan/telur) dan pantau berat badan anak berkala di Posyandu.")
            
        return "\n".join(context_snippets)

    def generate_response(self, user_query, session_id="default_session"):
        """Menghasilkan respon AI berdasarkan query user dan konteks knowledge base."""
        context_str = self._retrieve_relevant_context(user_query)
        
        # Susun prompt lengkap dengan Context Injection
        augmented_prompt = f"""
[KONTEKS DATA RESMI KEMENKES & PANDUAN PRODUK]:
{context_str}

[PERTANYAAN KADER POSYANDU]:
{user_query}

Tolong berikan jawaban yang solutif, ringkas, dan ramah berdasarkan konteks di atas.
"""

       
        if self.is_connected:
            try:
                # Ambil atau buat chat session
                if session_id not in self.chat_sessions:
                    self.chat_sessions[session_id] = self.model.start_chat(history=[])
                
                chat = self.chat_sessions[session_id]
                response = chat.send_message(augmented_prompt)
                return {
                    "status": "success",
                    "source": "gemini_api",
                    "response": response.text.strip(),
                    "context_used": context_str
                }
            except Exception as e:
                print(f"[GiziBot API ERROR] {e}. Mengalihkan ke respon fallback.")
        
     
        fallback_text = self._smart_offline_response(user_query, context_str)
        return {
            "status": "success",
            "source": "smart_offline_engine",
            "response": fallback_text,
            "context_used": context_str
        }

    def _smart_offline_response(self, query, context_str):
        query_l = query.lower()
        
        # 1. Cek Gejala Medis / Efek Samping / Alergi (Prioritas Utama Safety)
        symptom_keywords = ["demam", "muntah", "diare", "mencret", "alergi", "ruam", "sakit", "kejang", "sesak", "gatal", "gatel", "bentol", "bintik", "bersin", "pilek"]
        if any(w in query_l for w in symptom_keywords):
            return (
                "[PERHATIAN KESELAMATAN MEDIS]\n\n"
                "Jika balita mengalami gatal/ruam (gejala alergi), demam, atau muntah setelah mengonsumsi makanan/protein:\n\n"
                "1. SEGERA HENTIKAN sementara pemberian produk/makanan tersebut.\n"
                "2. Berikan cairan secukupnya (ASI/Air Putih) dan hindari menggaruk area kulit yang gatal.\n"
                "3. SEGERA SARANKAN ORANG TUA MERUJUK BALITA KE PUSKESMAS ATAU DOKTER ANAK untuk pemeriksaan alergi & medis lebih lanjut.\n\n"
                "Catatan: Reaksi gatal/ruam bisa menandakan alergi protein laut. Diperlukan pemeriksaan oleh tenaga medis profesional."
            )
        
        # 2. Cek Takaran / Dosis Produk
        elif any(w in query_l for w in ["dosis", "takaran", "cara", "olahan", "pakai", "campur", "gram", "sendok"]):
            return (
                "Halo Kader Posyandu! Berdasarkan Panduan Resmi Bubuk Protein Hidrolisat Ikan:\n\n"
                "• Usia 6-11 Bulan: 1 sendok teh (3-5 gram) per hari, dicampur ke MPASI lumat hangat.\n"
                "• Usia 12-23 Bulan: 1,5 - 2 sendok teh (5-8 gram) per hari.\n"
                "• Usia 24-59 Bulan: 2-3 sendok teh (10 gram) per hari.\n"
                "• Ibu Hamil/Menyusui: 1 sendok makan (12-15 gram) per hari.\n\n"
                "Pastikan dicampurkan saat makanan hangat, bukan mendidih, untuk menjaga kualitas proteinnya ya!"
            )
        elif "stunting" in query_l or "cegah" in query_l:
            return (
                "Untuk mencegah stunting pada balita, 5 pilar utama Kemenkes yang perlu diperhatikan:\n"
                "1. Berikan ASI Eksklusif hingga usia 6 bulan.\n"
                "2. Berikan MPASI kaya protein hewani (ikan, telur, ayam) mulai usia 6 bulan.\n"
                "3. Rutin timbang dan ukur tinggi anak setiap bulan di Posyandu.\n"
                "4. Lengkapi imunisasi dan berikan Vitamin A.\n"
                "5. Terapkan sanitasi bersih dan cuci tangan pakai sabun."
            )
        elif "rujuk" in query_l or "bahaya" in query_l or "merah" in query_l:
            return (
                "[PERHATIAN] Segera sarankan orang tua merujuk balita ke Puskesmas jika:\n"
                "1. Berat badan tidak naik selama 2 bulan berturut-turut (T-Tanda Merah KMS).\n"
                "2. Tinggi badan berada di bawah garis -3 SD (Stunting Sangat Pendek).\n"
                "3. Balita lesu, menolak makan > 2 hari, atau mengalami diare berulang."
            )
        else:
            return (
                f"Terima kasih atas pertanyaannya, Kader! Berikut ringkasan panduan gizi resmi:\n\n{context_str}\n\n"
                "Jika balita mengalami keluhan kesehatan serius, pastikan untuk menganjurkan rujukan ke Puskesmas terdekat ya."
            )

if __name__ == "__main__":
    bot = GiziBotEngine()
    print("\n--- Testing GiziBot Engine ---")
    res = bot.generate_response("Bagaimana takaran bubuk protein ikan untuk bayi 8 bulan?")
    print("Respon AI:\n", res["response"])
