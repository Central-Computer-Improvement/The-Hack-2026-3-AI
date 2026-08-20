# 🔌 Panduan Handoff Web Developer: Integrasi GiziBot API

Panduan ini ditujukan untuk **Tim Web Developer (Backend & Frontend)** untuk mengintegrasikan komponen AI GiziBot ke dalam website utama.

---

## 🚀 1. Jalankan Server API
Jalankan server API GiziBot di terminal:
```bash
python app.py
```
Server akan berjalan secara lokal di: `http://localhost:8000`  
Dokumentasi Swagger UI interaktif tersedia di: `http://localhost:8000/docs`

---

## 📡 2. Spesifikasi Endpoint

### Endpoint Chat (`POST /api/chat`)
Endpoint utama untuk mengirim pertanyaan kader Posyandu dan menerima balasan AI.

*   **URL**: `http://localhost:8000/api/chat`
*   **Method**: `POST`
*   **Header**: `Content-Type: application/json`

#### Request Body (JSON):
```json
{
  "message": "Berapa takaran bubuk protein ikan untuk anak usia 8 bulan?",
  "session_id": "posyandu_session_123" 
}
```
*Catatan: `session_id` bersifat opsional. Jika dikirimkan, GiziBot akan mengingat konteks percakapan sebelumnya untuk sesi tersebut.*

#### Response Body Success (JSON):
```json
{
  "status": "success",
  "session_id": "posyandu_session_123",
  "response": "Halo Kader Posyandu! Berdasarkan Panduan Resmi: Usia 6-11 bulan cukup 1 sendok teh (3-5 gram) per hari...",
  "source": "gemini_api"
}
```

---

## 💻 3. Contoh Kode Integrasi

### Contoh Fetch di Frontend (JavaScript / React / Vue):
```javascript
async function sendChatMessage(userMessage, sessionId = null) {
  const response = await fetch('http://localhost:8000/api/chat', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      message: userMessage,
      session_id: sessionId
    })
  });
  
  const data = await response.json();
  return data.response; // Tampilkan teks ini di chat bubble UI
}
```

### Contoh cURL Test:
```bash
curl -X POST "http://localhost:8000/api/chat" \
     -H "Content-Type: application/json" \
     -d '{"message": "Bagaimana cara mencegah stunting pada balita 1 tahun?"}'
```
