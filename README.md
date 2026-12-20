# 📚 Smart PDF RAG – AI-Powered PDF Question Answering System

## 📌 Project Overview

Smart PDF RAG is an AI-powered application that allows users to upload PDF documents and ask questions based on their content.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded PDFs and generate accurate, context-based answers using Google's Gemini API.

Instead of manually searching through lengthy PDF documents, users can simply upload a PDF and ask questions in natural language.

## 🚀 Features

- Upload PDF documents.
- Extract text from PDF files using PyMuPDF.
- Split extracted text into smaller chunks.
- Generate text embeddings using Gemini.
- Store and search embeddings using FAISS.
- Retrieve the top 3 relevant text chunks.
- Generate answers using Gemini 2.5 Flash.
- Provide answers based on the uploaded document.
- Simple and interactive Streamlit interface.
- Access the application through a web browser.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Streamlit** – Web application interface.
- **PyMuPDF** – PDF text extraction.
- **Gemini API** – Text embeddings and answer generation.
- **FAISS** – Vector database for similarity search.
- **NumPy** – Numerical operations.

## ⚙️ How It Works

The application follows these steps:

1. **PDF Upload:** User uploads a PDF document.
2. **Text Extraction:** PyMuPDF extracts text from the PDF.
3. **Text Chunking:** Extracted text is divided into smaller chunks.
4. **Embedding Generation:** Gemini generates vector embeddings for each chunk.
5. **Vector Storage:** FAISS stores the embeddings.
6. **Question Input:** User enters a question.
7. **Information Retrieval:** FAISS retrieves the top 3 relevant chunks.
8. **Answer Generation:** Gemini generates an answer using the retrieved context.

## 📂 Project Structure

```text
Smart_PDF_RAG/
│
├── app.py
├── rag.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shwetadeshpande27/Smart_PDF_RAG.git
```

### 2. Navigate to the Project Folder

```bash
cd Smart_PDF_RAG
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Set your Gemini API key as an environment variable:

```bash
set GEMINI_API_KEY=your_api_key
```

For Streamlit Cloud deployment, configure the key under App Settings → Secrets.

### 7. Run the Application

```bash
streamlit run app.py
```

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud**.

**Live Application:** https://smartpdfrag-pbxstkrtxwu8ehxfvrgvgq.streamlit.app/

## 🎯 Future Enhancements

- Support multiple PDF uploads.
- Improve document retrieval accuracy.
- Add chat history.
- Support additional document formats.
- Improve the user interface.

## 👩‍💻 Author

**Shweta Santosh Deshpande**

B.Tech – Information Technology

GitHub: https://github.com/shwetadeshpande27

---

⭐ If you find this project useful, feel free to explore the repository!
