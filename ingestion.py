
import os
import pickle

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

PDF_PATH = "data/data.pdf"
VECTOR_PATH = "vectorstore/faiss_index"

# 1. Load PDF
print("Loading PDF...")

loader = PyPDFLoader(PDF_PATH)
documents = loader.load()

print("Total pages:", len(documents))

# 2. Split documents
print("Splitting documents...")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(documents)

print("Total chunks:", len(chunks))

# 3. Save chunks
os.makedirs("vectorstore", exist_ok=True)

with open("vectorstore/chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print("Chunks saved successfully!")

# 4. Create embeddings
print("Creating embeddings...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 5. Create FAISS database
print("Creating FAISS database...")

vector_db = FAISS.from_documents(chunks, embeddings)

# 6. Save FAISS database
vector_db.save_local(VECTOR_PATH)

print("FAISS database saved successfully!")
print("Ingestion completed!")
