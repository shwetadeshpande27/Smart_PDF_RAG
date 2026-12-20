
import requests
import pymupdf
import faiss
import numpy as np


# Ollama configuration
OLLAMA_URL = "http://localhost:11434"

EMBED_MODEL = "nomic-embed-text"
LLM_MODEL = "llama3.2"


# 1. Extract text from PDF
def extract_text(pdf_path):

    document = pymupdf.open(pdf_path)

    text = ""

    try:
        for page in document:
            text += page.get_text() + "\n"
    finally:
        document.close()

    if not text.strip():
        raise ValueError(
            "No readable text found in this PDF. "
            "It may be a scanned PDF."
        )

    return text


# 2. Split text into chunks
def split_text(text, chunk_size=300, overlap=50):

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk size or overlap.")

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# 3. Generate embeddings in batches
def get_embeddings(texts):

    all_embeddings = []
    batch_size = 16

    for start in range(0, len(texts), batch_size):

        batch = texts[start:start + batch_size]

        response = requests.post(
            f"{OLLAMA_URL}/api/embed",
            json={
                "model": EMBED_MODEL,
                "input": batch,
                "keep_alive": "10m"
            },
            timeout=(10, 300)
        )

        response.raise_for_status()

        result = response.json()

        all_embeddings.extend(result["embeddings"])

    if not all_embeddings:
        raise ValueError("Could not generate embeddings.")

    return np.asarray(all_embeddings, dtype="float32")


# 4. Create FAISS vector database
def create_vector_database(chunks):

    if not chunks:
        raise ValueError("No text chunks available.")

    embeddings = get_embeddings(chunks)

    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return index


# 5. Retrieve relevant information
def retrieve_context(question, index, chunks, top_k=3):

    query_embeddings = get_embeddings([question])

    faiss.normalize_L2(query_embeddings)

    k = min(top_k, len(chunks))

    scores, indices = index.search(
        query_embeddings,
        k
    )

    relevant_chunks = []

    for i in indices[0]:

        if i != -1:
            relevant_chunks.append(chunks[i])

    return "\n\n".join(relevant_chunks)


# 6. Generate answer using Llama 3.2
def generate_answer(question, context):

    prompt = f"""
You are a helpful PDF document assistant.

Answer the user's question using the provided
document context.

If the answer is not available in the context,
clearly say that it is not found in the PDF.

Do not invent information.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": LLM_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "keep_alive": "10m",
            "options": {
                "num_predict": 256,
                "temperature": 0.2
            }
        },
        timeout=(10, 600)
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]


# 7. Complete RAG pipeline
def ask_question(question, index, chunks):

    if not question.strip():
        raise ValueError("Please enter a question.")

    context = retrieve_context(
        question,
        index,
        chunks
    )

    if not context.strip():
        return "No relevant information found in the PDF."

    answer = generate_answer(
        question,
        context
    )

    return answer
