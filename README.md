# 💰 Smart Expense Visualizer with ML Insights

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://smart-expense-visualizer.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/MarkJr24/Smart-Expense-Visualizer?style=social)](https://github.com/MarkJr24/Smart-Expense-Visualizer)

> **A modern, intelligent personal finance dashboard and expense tracking application powered by Streamlit, Machine Learning, and Computer Vision.**

🔗 **Live Demo:** [smart-expense-visualizer.streamlit.app](https://smart-expense-visualizer.streamlit.app/)

---

## 🌟 Key Features

| Feature | Description |
| :--- | :--- |
| 📅 **Interactive Calendar View** | Monthly and daily calendar layout displaying daily spending aggregates and transaction details. |
| 📊 **Advanced Analytics & Charts** | Interactive Plotly and Seaborn visualizations: category breakdowns, monthly spending trends, and transaction distributions. |
| 🧠 **Smart AI Insights** | Statistical anomaly detection, budget pacing, category dominance analysis, and automated financial recommendations. |
| 🧾 **OCR Receipt Scanner** | Automated bill/receipt scanning powered by Google Cloud Vision API to extract amounts, dates, and categories directly from receipts. |
| 🤖 **Financial AI Chatbot** | Natural language queries (e.g., *"How much did I spend on Food last month?"* or *"Top expenses in January"*) with rule-based and LLM fallback support. |
| 🚨 **Budget Alerts & Monitoring** | Dynamic budget thresholds and instant alerts when category spending exceeds preset targets. |
| 🔁 **Recurring Expense Detector** | Automatically recognizes recurring bills and subscription patterns across your transactions. |
| 📤 **Multi-Format Export** | Export your expense records into styled **PDF reports**, **Excel spreadsheets (`.xlsx`)**, or raw **CSV files**. |
| 🎤 **Voice Input Support** | Log expenses using speech-to-text input (powered by SpeechRecognition). |

---

## 🚀 Quick Start Guide

### 1. Clone the Repository
```bash
git clone https://github.com/MarkJr24/Smart-Expense-Visualizer.git
cd Smart-Expense-Visualizer
```

### 2. Set Up Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit App
```bash
streamlit run app.py
```
Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## ☁️ Cloud Deployment

### Streamlit Community Cloud (Recommended)
1. Fork or push this repository to your GitHub account.
2. Sign in to [share.streamlit.io](https://share.streamlit.io).
3. Click **"New App"** and select:
   - **Repository:** `MarkJr24/Smart-Expense-Visualizer`
   - **Branch:** `main`
   - **Main file path:** `app.py` (or `streamlit_app.py`)
4. Click **"Deploy"**!

### GitHub Codespaces / Dev Containers
This repository includes a ready-to-use `.devcontainer/` setup. Simply click **"Open in GitHub Codespaces"** on GitHub to start the application with all system libraries and Python packages pre-installed.

---

## ⚙️ Environment Variables (Optional)

Create a `.env` file in the root directory to enable external integrations:

```env
# Google Cloud Vision OCR (for receipt scanning)
GOOGLE_CLOUD_VISION_API_KEY="your_google_cloud_vision_api_key"

# OpenAI API Key (for LLM-powered natural language chat)
OPENAI_API_KEY="your_openai_api_key"
```

---

## 📂 Project Architecture

```text
Smart-Expense-Visualizer/
│
├── app.py                     # Main Streamlit application entrypoint
├── streamlit_app.py           # Streamlit Cloud loader
├── packages.txt               # Linux system dependencies (portaudio, etc.)
├── requirements.txt           # Python package requirements
│
├── components/                # UI layout components
│   ├── calendar_view.py       # Calendar tab visualization
│   ├── charts.py              # Visual charts & Plotly figures
│   ├── sidebar.py             # App navigation sidebar & controls
│   └── smart_insights.py      # Statistical insights & recommendations
│
├── features/                  # Core feature implementations
│   ├── add_expense.py         # Add/Edit/Delete expense & OCR form
│   ├── budget_alerts.py       # Budget threshold alerts
│   ├── export_data.py         # PDF, Excel, and CSV export logic
│   ├── monthly_comparison.py  # Month-over-month trend analysis
│   ├── recurring_detector.py  # Subscription & recurring bill detector
│   └── voice_input.py         # Real-time microphone/voice logging
│
├── chatbot/                   # Intelligent assistant
│   ├── bot.py                 # Chat interface
│   ├── query_handler.py       # Natural language financial query engine
│   └── charts.py              # Visual summaries generated in chat
│
├── ocr/                       # Receipt scanner modules
│   ├── bill_scanner.py        # Cloud Vision OCR interface
│   └── extractor_utils.py     # Regex and heuristic expense parser
│
├── utils/                     # Utility helpers
│   ├── helpers.py             # Data loading, saving, and shared path resolver
│   └── validators.py          # Input validation helpers
│
├── data/                      # Data storage
│   ├── sample_expenses.csv    # Default starter data for new deployments
│   └── recurring_expenses.csv # Sample recurring templates
│
└── .devcontainer/             # DevContainer configuration for Codespaces/VSCode
```

---

## 🛠️ Tech Stack

- **Frontend & App Framework:** [Streamlit](https://streamlit.io/)
- **Data Analysis & Manipulation:** [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Data Visualizations:** [Plotly](https://plotly.com/), [Matplotlib](https://matplotlib.org/), [Seaborn](https://seaborn.pydata.org/)
- **Computer Vision (OCR):** Google Cloud Vision API, Pillow
- **Machine Learning:** Scikit-Learn
- **Reporting:** FPDF, XlsxWriter
- **Audio Processing:** SpeechRecognition, PyAudio

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!
Feel free to check the [issues page](https://github.com/MarkJr24/Smart-Expense-Visualizer/issues).

---

## 📄 License

This project is open-source and licensed under the [MIT License](LICENSE).
