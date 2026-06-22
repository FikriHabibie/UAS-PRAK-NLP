# 🎓 Campus Information Assistant

Campus Information Assistant adalah sistem tanya jawab berbasis NLP/LLM yang dirancang untuk membantu mahasiswa memperoleh informasi akademik kampus secara interaktif melalui antarmuka web.

Project ini dikembangkan sebagai tugas Ujian Akhir Semester (UAS) mata kuliah Natural Language Processing (NLP) dengan mengimplementasikan tiga library utama, yaitu **LangChain**, **LangGraph**, dan **LangSmith**.

---


## 📸 Tampilan Aplikasi

![Campus Information Assistant](assets/home.png)

## ✨ Fitur

* Chatbot informasi akademik berbasis LLM
* Antarmuka web sederhana dan responsif
* Klasifikasi pertanyaan akademik menggunakan workflow LangGraph
* Prompt engineering menggunakan LangChain
* Monitoring dan tracing menggunakan LangSmith
* Integrasi dengan KoboLLM melalui OpenAI-compatible API

---

## 🛠️ Teknologi yang Digunakan

### Backend

* FastAPI
* Python 3.10+

### Frontend

* HTML
* CSS
* JavaScript

### Library NLP/LLM

* LangChain
* LangGraph
* LangSmith
* OpenAI SDK
* KoboLLM

---

## 🏗️ Arsitektur Sistem

```text
Frontend (HTML, CSS, JavaScript)
                │
                ▼
            FastAPI
                │
                ▼
           LangGraph
                │
                ▼
           LangChain
                │
                ▼
             KoboLLM
                │
                ▼
           LangSmith
```

Workflow LangGraph:

```text
START
  │
  ▼
classifier_node
  │
  ▼
answer_node
  │
  ▼
validator_node
  │
  ▼
END
```

---

## 📂 Struktur Folder

```text
campus-information-assistant/
├── .env.example
├── app.js
├── index.html
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalasi

Clone repository:

```bash
git clone https://github.com/username/campus-information-assistant.git

cd campus-information-assistant
```

Buat virtual environment:

```bash
python -m venv venv
```

Aktifkan virtual environment.

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Konfigurasi Environment

Buat file `.env` dan isi dengan konfigurasi berikut:

```env
KOBOILLM_API_KEY=YOUR_KOBOILLM_API_KEY

KOBOILLM_BASE_URL=https://api.koboillm.com/v1

KOBOILLM_MODEL=gemini/gemini-2.5-flash

LANGCHAIN_TRACING_V2=true

LANGCHAIN_API_KEY=YOUR_LANGSMITH_API_KEY

LANGCHAIN_PROJECT=Campus-Information-Assistant
```

> Jangan pernah mengunggah file `.env` yang berisi API key asli ke GitHub.

---

## ▶️ Menjalankan Aplikasi

Jalankan server:

```bash
python main.py
```

Buka browser dan akses:

```text
http://127.0.0.1:8000
```

---

## 💬 Contoh Pertanyaan

* Bagaimana cara mengisi KRS?
* Apa syarat mendapatkan beasiswa?
* Kapan jadwal pembayaran UKT?
* Bagaimana prosedur cuti akademik?
* Apa itu program MBKM?
* Apa syarat mengikuti wisuda?

---

## 📊 Implementasi Library Wajib

### LangChain

Digunakan untuk:

* Prompt template
* Chain LLM
* Integrasi model KoboLLM

### LangGraph

Digunakan untuk:

* Workflow agent
* Routing proses
* Validasi respons

### LangSmith

Digunakan untuk:

* Tracing
* Monitoring
* Observasi prompt dan output
* Analisis performa sistem

---

## 🎥 Kebutuhan UAS

Project ini memenuhi ketentuan UAS:

* Sistem berbasis NLP/LLM
* Menggunakan LangChain
* Menggunakan LangGraph
* Menggunakan LangSmith
* Menampilkan implementasi ketiga library pada kode
* Repository GitHub bersifat public
* Memiliki dokumentasi README

---

## 👨‍💻 Pengembang

Nama: [Isi Nama Kamu]

NIM: [Isi NIM Kamu]

Mata Kuliah: Natural Language Processing

Universitas: [Isi Nama Universitas]

Tahun: 2026
