import requests
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

DB_PATH = "chroma_db"

def get_context(query):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    results = db.similarity_search(query, k=3)

    context = "\n\n".join([doc.page_content for doc in results])
    return context

def chat():
    print("ECE RAG Assistant running. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        context = get_context(user_input)

        prompt = f"""
You are an ECE tutor. Use the context below to answer.

RULES:
- Only use the context provided below
- If the answer is not in the context, say: "Not found in notes"
- Do NOT use outside knowledge


CONTEXT:
{context}

QUESTION:
{user_input}

Explain clearly step by step.
"""

        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3.2:1b",
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "stream": False
            }
        )

        print("\nAI:", response.json()["message"]["content"], "\n")

if __name__ == "__main__":
    chat()

print("TOP MATCHED CONTEXT:\n")
print(context)