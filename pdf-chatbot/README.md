# AI-Powered PDF Question Answering Chatbot
RAG app: Streamlit, pypdf, NumPy and Ollama. Free, runs locally.

## Setup
1. Install Ollama from https://ollama.com
2. `ollama pull llama3.2`
3. `ollama pull nomic-embed-text`
4. `pip install -r requirements.txt`
5. `streamlit run app.py`

## How it works
PDF text -> chunks -> embeddings -> most similar chunks -> LLM answer with page numbers.

## Limits
Text PDFs only. Each question is answered on its own (no follow-up memory).

## Improvements to try
Add OCR, chat memory, a vector database or a LangChain version.
