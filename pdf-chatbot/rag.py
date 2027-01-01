"""RAG steps: read PDF -> chunk -> embed -> retrieve -> answer."""
import numpy as np
import ollama
from pypdf import PdfReader

EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "llama3.2"


def read_pdf(file):
    """Return a list of (page_number, text)."""
    reader = PdfReader(file)
    return [(i, page.extract_text() or "") for i, page in enumerate(reader.pages, 1)]


def make_chunks(pages, size=800, overlap=150):
    chunks = []
    for page, text in pages:
        text = " ".join(text.split())
        for start in range(0, len(text), size - overlap):
            chunks.append({"page": page, "text": text[start:start + size]})
    return chunks


def embed(texts):
    vectors = np.array(ollama.embed(model=EMBED_MODEL, input=texts)["embeddings"])
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


def retrieve(question, chunks, vectors, k=4):
    """Pick the k chunks most similar to the question (cosine similarity)."""
    scores = vectors @ embed([question])[0]
    return [chunks[i] for i in np.argsort(scores)[::-1][:k]]


def answer(question, context_chunks):
    context = "\n\n".join(f"[Page {c['page']}] {c['text']}" for c in context_chunks)
    system = ("Answer only from the context. Mention page numbers. "
              "If the answer is not there, say you don't know.")
    reply = ollama.chat(model=CHAT_MODEL, messages=[
        {"role": "system", "content": system},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
    ])
    return reply["message"]["content"]
