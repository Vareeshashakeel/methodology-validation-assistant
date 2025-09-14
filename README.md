# 🔍 Methodology Validation Assistant

A sophisticated AI system that helps researchers validate their methodologies by analyzing academic papers.

## 🚀 Features
- PDF upload and processing
- Academic paper search
- AI-powered analysis
- Validation reports with citations

## 🛠️ Installation
```bash
# Create virtual environment
python -m venv rag_env
rag_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up API key (get from https://console.groq.com/)
echo "GROQ_API_KEY=your_key_here" > .env

# Run the app
streamlit run app.py