
import os
from dotenv import load_dotenv
from google import genai

from retrieval import load_hybrid_retriever

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_GEN_MODEL", "gemini-3.5-flash")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY missing in .env")

# Initialize Gemini
client = genai.Client(api_key=API_KEY)

# Load hybrid retriever
print("Loading Hybrid Retriever...")
retriever = load_hybrid_retriever()

print("RAG Pipeline Ready!")


def answer_question(question):

    # 1. Retrieve relevant documents
    print("\nSearching documents...")

    documents = retriever.invoke(question)

    if not documents:
        return "No relevant information found.", []

    # 2. Prepare context
    context_parts = []
    sources = []

    for doc in documents:

        page = doc.metadata.get("page", "Unknown")

        if isinstance(page, int):
            page_number = page + 1
        else:
            page_number = page

        context_parts.append(
            f"[Source: Page {page_number}]\n"
            f"{doc.page_content}"
        )

        if page_number not in sources:
            sources.append(page_number)

    context = "\n\n".join(context_parts)

    # 3. Create prompt
    prompt = f"""
You are a helpful Telangana Summit research assistant.

Answer the user's question using ONLY the provided context.

Instructions:
1. Give accurate and clear answers.
2. Use simple English.
3. Do not invent facts or figures.
4. If information is unavailable, say so.
5. Organize answers using headings and bullet points when useful.
6. Mention source page numbers for important information.
7. Distinguish investment pledges from actual investments.

CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # 4. Generate answer using Gemini
    print("Generating answer using Gemini...")

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    answer = response.text or "Gemini did not return an answer."

    return answer, sources


# 5. Run terminal chatbot
if __name__ == "__main__":

    print("\n================================")
    print(" TELANGANA SUMMIT RAG CHATBOT")
    print("================================")

    while True:

        question = input("\nEnter your question (or type exit): ")

        if question.lower().strip() == "exit":
            print("Thank you for using Telangana Summit RAG!")
            break

        if not question.strip():
            print("Please enter a valid question.")
            continue

        try:
            answer, sources = answer_question(question)

            print("\n========== FINAL ANSWER ==========")
            print(answer)

            print("\n========== SOURCE PAGES ==========")
            print(", ".join(map(str, sources)))

        except Exception as e:
            print("Error:", e)
