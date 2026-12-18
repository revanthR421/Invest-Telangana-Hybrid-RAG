# 🏢 Invest Telangana Global Summit 2026 – AI-Powered Hybrid RAG Assistant

An intelligent document-based Question Answering System built using **Retrieval-Augmented Generation (RAG)** to provide accurate and relevant information from the Invest Telangana Global Summit 2026 report.

The application combines semantic search, keyword-based retrieval, and Google's Gemini AI to understand user questions and generate context-aware answers directly from the PDF document.

## 🚀 Project Overview

The Invest Telangana Hybrid RAG Assistant allows users to interact with the summit report through a simple and interactive Streamlit interface.

Instead of manually searching through lengthy PDF documents, users can ask questions in natural language and receive relevant answers along with their source references and page numbers.

## 🛠️ Technologies & Tools

- **Python** – Core programming language
- **Streamlit** – Interactive web application
- **LangChain** – Document processing and RAG workflow
- **Google Gemini** – AI-powered answer generation
- **FAISS** – Vector similarity search
- **BM25** – Keyword-based document retrieval
- **Reciprocal Rank Fusion (RRF)** – Combines multiple retrieval results
- **HuggingFace Embeddings** – Text embedding generation
- **Sentence Transformers** – Semantic representation of text

## ✨ Key Features

- 📄 **PDF Processing:** Extracts content from the Invest Telangana Summit report.
- ✂️ **Text Chunking:** Divides large documents into manageable text segments.
- 🧠 **Semantic Retrieval:** Finds relevant content using FAISS vector search.
- 🔎 **Keyword Retrieval:** Uses BM25 to identify keyword-related information.
- 🔗 **Hybrid Search:** Combines semantic and keyword results using RRF.
- 🤖 **AI-Based Responses:** Generates answers using Google Gemini.
- 📚 **Source References:** Displays retrieved information with page numbers.
- 💬 **Interactive Chat:** Allows users to ask questions naturally.
- 🕘 **Chat History:** Maintains previous conversation messages.
- 🧹 **Clear Chat:** Provides an option to clear the conversation.

## 📂 Project Architecture

```text
telangana_summit_rag/
│
├── data/
│   └── data.pdf
│
├── vectorstore/
│
├── venv/
│
├── app.py
├── ingestion.py
├── query.py
├── rag_pipeline.py
├── retrieval.py
├── test_gemini.py
│
├── requirements.txt
├── README.md
└── .env
```

## ⚙️ Setup and Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd telangana_summit_rag
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

## 🔐 Configure API Key

Create a `.env` file in the root project directory and add your Google Gemini API key.

```env
GOOGLE_API_KEY=your_gemini_api_key
```

**Important:** Keep your API key private. Never upload your `.env` file to GitHub.

## ▶️ Running the Application

### Step 1: Process the PDF Document

```bash
python ingestion.py
```

This step processes the PDF, extracts its content, creates text chunks, generates embeddings, and prepares the vector database.

### Step 2: Launch the Streamlit Application

```bash
streamlit run app.py
```

### Step 3: Interact with the Assistant

- Open the local Streamlit URL displayed in your terminal.
- Enter your question about the Invest Telangana Global Summit 2026.
- Get AI-generated answers based on retrieved document content.
- View relevant source references and page numbers.

## 🔄 Working Architecture

The project follows a Hybrid Retrieval-Augmented Generation workflow:

1. **Document Loading:** Loads the Invest Telangana Summit PDF report.
2. **Text Extraction:** Extracts readable content from the document.
3. **Text Splitting:** Splits extracted text into fixed-size chunks.
4. **Embedding Generation:** Converts text chunks into numerical vectors using HuggingFace embeddings.
5. **Vector Storage:** Stores the generated embeddings in FAISS.
6. **Semantic Search:** Retrieves relevant chunks using vector similarity.
7. **Keyword Search:** Retrieves matching chunks using BM25.
8. **Result Fusion:** Combines both retrieval results using Reciprocal Rank Fusion.
9. **Answer Generation:** Sends relevant context to Google Gemini to generate an answer.
10. **Response Display:** Shows the generated answer and its supporting document sources in Streamlit.

## 🎯 Project Objective

The main objective of this project is to make large PDF reports easier to understand and explore through an AI-powered conversational interface.

It demonstrates the practical implementation of Hybrid RAG by combining semantic retrieval, keyword matching, and generative AI.

## 👨‍💻 Developed By

**Revanth**

Python Full Stack Developer | AI & Machine Learning Enthusiast

---

⭐ If you find this project interesting, feel free to explore and improve it!
