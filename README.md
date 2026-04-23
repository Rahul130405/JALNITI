# 💧 JALNITI AI

### 🌱 Intelligent Water Management Assistant for Sustainable Agriculture

![AI](https://img.shields.io/badge/AI-LLM-blue)
![Python](https://img.shields.io/badge/Python-3.10+-green)
![Flask](https://img.shields.io/badge/Backend-Flask-black)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ⚡ TL;DR

* 🧠 **Local AI-powered** groundwater assistant
* 🌦️ **Real-time weather** + rainfall analytics
* 🌍 **Multi-language support** for farmers
* 🔒 **100% privacy-first** (runs locally)

---

## 🌍 Why JALNITI AI?

Water scarcity is a growing crisis, especially in agriculture. Farmers often lack **accessible, real-time insights** about groundwater and weather conditions.

👉 **JALNITI AI bridges this gap** by combining:
* Local AI intelligence
* Weather data
* Visual analytics

into a single, easy-to-use system.

---

## 🚀 Key Features

### 🧠 AI Assistant (Local LLM)
* Powered by **DeepSeek-R1-Distill-Qwen-1.5B**
* Runs fully **offline** → no data leakage
* Domain-specific knowledge: groundwater, hydrology, and irrigation.

### 📊 Interactive Dashboard
* Visualizes **groundwater levels + rainfall trends**
* Built using **Chart.js** for dynamic graphs
* Assists in **data-driven decision-making** for irrigation planning.

### ☁️ Real-Time Weather Integration
* Integrated with **OpenWeatherMap API**
* Provides current weather and forecast insights to enhance farming decisions.

### 🌍 Multi-Language Support
* Supports: **English | Hindi | Punjabi | Gujarati | Tamil | Marathi**
* Designed for **real accessibility** in rural India.

### 🔐 Secure Authentication
* OTP-based login system via **SMTP-based verification**
* Ensures secure and verified user access.

---

## 🧠 Tech Stack

| Layer    | Technologies                                    |
| -------- | ----------------------------------------------- |
| **Backend**  | Flask, Python                                   |
| **AI/ML**    | PyTorch, Transformers, Accelerate, BitsAndBytes |
| **Frontend** | HTML, CSS, JavaScript, Chart.js                 |
| **APIs**     | OpenWeatherMap                                  |
| **Models**   | DeepSeek-R1 (LLM), Whisper (STT), Kokoro (TTS)  |

---

## 🏗️ System Architecture

```text
User → Flask Backend → Local LLM (DeepSeek)
     → Weather API → Dashboard (Chart.js)
```
👉 Combines **AI + Data + Visualization** in real time.

---

## 📂 Project Structure

```text
jalniti/
├── app.py                      # Flask entry point
├── config.json                 # LLM + API configs
├── templates/                  # UI (Jinja2)
├── static/                     # CSS / JS / assets
├── local-ai-voice-chatbot-main/# Core AI module
└── emaildb.py                  # Authentication logic
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-repo/jalniti.git
cd jalniti
```

### 2️⃣ Install Dependencies
```bash
pip install Flask requests torch transformers accelerate bitsandbytes hf_xet
```

### 3️⃣ Configure the Model
Ensure `config.json` is present in the root:
```json
{
  "llm": {
    "model_id": "deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B",
    "temperature": 0.7,
    "max_new_tokens": 150
  }
}
```


## 🔐 Privacy First

* Runs **locally** on your hardware.
* No external AI API dependencies for chat.
* Sensitive agricultural and groundwater data stays **secure**.

---

## 👨‍💻 Key Contributions

* **Full-Stack AI System**: Designed and developed the end-to-end architecture.
* **Model Integration**: Successfully integrated local LLMs with 8-bit quantization for performance.
* **Data Visualization**: Built an interactive dashboard using Chart.js for rainfall and groundwater insights.
* **Localization**: Implemented a comprehensive multi-language support system for regional accessibility.
* **Secure Auth**: Developed an OTP authentication system using SMTP.

---

## 🔮 Future Roadmap

- [ ] Integration with **CGWB (Central Ground Water Board)** datasets.
- [ ] Predictive groundwater analytics using historical trends.
- [ ] Full voice-to-voice interaction in the web interface.
- [ ] Dockerization for easy deployment.

---

## 📜 License

This project is licensed under the **MIT License** — feel free to use and modify!
