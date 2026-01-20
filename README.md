# 🚀 EchoBrief-AI: Real-Time Abstractive News Summarizer

**EchoBrief-AI** is a professional-grade Python application that automates the process of staying informed. By combining custom web scraping with state-of-the-art Natural Language Processing (NLP), the app fetches live technology news and generates concise, human-like summaries.

---

## 🌟 Features
- **Live Web Scraping:** Dynamically extracts the latest headlines and article content from BBC Technology news using `BeautifulSoup`.
- **Abstractive Summarization:** Uses the **BART (Bidirectional and Auto-Regressive Transformers)** model from HuggingFace to rewrite articles into short, readable summaries (rather than just cutting and pasting sentences).
- **Interactive Dashboard:** Built with a modern `Streamlit` interface for an easy user experience.
- **Model Caching:** Optimized performance using Streamlit's caching mechanisms to ensure the AI model loads efficiently.

---

## 🛠️ Tech Stack
- **Language:** Python 3.12
- **NLP Engine:** HuggingFace Transformers (Model: `facebook/bart-large-cnn`)
- **Scraping:** BeautifulSoup4 & Requests
- **Frontend:** Streamlit
- **Deep Learning Framework:** PyTorch

---

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/susmitagoswami009/EchoBrief-AI.git](https://github.com/susmitagoswami009/EchoBrief-AI.git)
   cd EchoBrief-AI
