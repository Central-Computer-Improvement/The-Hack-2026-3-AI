# Panduan Handoff Web Developer: Integrasi GiziBot API

Panduan ini ditujukan untuk **Tim Web Developer (Backend & Frontend)** untuk mengintegrasikan komponen AI GiziBot ke dalam website utama.

---

## 1. Jalankan Server API

### Step A: Pasang API Key (Sebelum Menjalankan Server)
Sebelum menjalankan server, pastikan men-set `GEMINI_API_KEY` di terminal:

* **Windows PowerShell**:
  ```powershell
  $env:GEMINI_API_KEY="masukkan_gemini_api_key_di_sini"
  ```
* **Windows CMD**:
  ```cmd
  set GEMINI_API_KEY=masukkan_gemini_api_key_di_sini
  ```
* **Linux / Mac / Server Web**:
  ```bash
  export GEMINI_API_KEY="masukkan_gemini_api_key_di_sini"
  ```

### Step B: Jalankan Server FastAPI
Jalankan server API GiziBot di terminal:
```bash
python app.py
```
Server akan berjalan secara lokal di: `http://localhost:8000`  
Dokumentasi Swagger UI interaktif tersedia di: `http://localhost:8000/docs`

---

## 2. Spesifikasi Endpoint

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

## 3. Contoh Kode Integrasi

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
  return data.response;
}
```

### Contoh cURL Test:
```bash
curl -X POST "http://localhost:8000/api/chat" -H "Content-Type: application/json" -d '{"message": "Bagaimana cara mencegah stunting pada balita 1 tahun?"}'
```
