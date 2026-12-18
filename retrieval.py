
import pickle

from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_huggingface import HuggingFaceEmbeddings


def load_hybrid_retriever():

    # Load embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Load FAISS
    vector_db = FAISS.load_local(
        "vectorstore/faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    faiss_retriever = vector_db.as_retriever(
        search_kwargs={"k": 3}
    )

    # Load chunks
    with open("vectorstore/chunks.pkl", "rb") as f:
        chunks = pickle.load(f)

    # BM25 keyword retrieval
    bm25_retriever = BM25Retriever.from_documents(chunks)
    bm25_retriever.k = 3

    # Hybrid retrieval using RRF
    ensemble_retriever = EnsembleRetriever(
        retrievers=[faiss_retriever, bm25_retriever],
        weights=[0.5, 0.5]
    )

    return ensemble_retriever


if __name__ == "__main__":

    retriever = load_hybrid_retriever()

    question = input("Enter your question: ")

    results = retriever.invoke(question)

    for doc in results:
        print("\nRetrieved Content:")
        print(doc.page_content)
        print("Page:", doc.metadata.get("page", "Unknown"))
