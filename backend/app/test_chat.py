import faiss
import numpy as np
from openai import OpenAI

# -----------------
# 1. Setup
# -----------------
client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

# Example knowledge base
documents = [
    "FAISS is a library for efficient similarity search and clustering of dense vectors.",
    "Chatbots use vector databases to retrieve relevant information.",
    "OpenAI provides models like GPT-4.1-mini for chat applications.",
    "Python is widely used in AI and machine learning development.",
    "The capital of India is New Delhi."
]

# -----------------
# 2. Generate embeddings using Ada
# -----------------
def embed_text(texts):
    response = client.embeddings.create(
        model="text-embedding-3-small",  # or "text-embedding-ada-002"
        input=texts
    )
    return np.array([data.embedding for data in response.data])

doc_embeddings = embed_text(documents)

dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)

# Normalize for cosine similarity
faiss.normalize_L2(doc_embeddings)
index.add(doc_embeddings)

print(f"FAISS index built with {index.ntotal} documents.")

# -----------------
# 3. Chatbot function
# -----------------
def chatbot(query, k=2):
    # Encode query
    query_vec = embed_text([query])
    faiss.normalize_L2(query_vec)

    # Search in FAISS
    distances, indices = index.search(query_vec, k)

    # Collect retrieved docs
    retrieved = [documents[i] for i in indices[0]]

    # Create context
    context = "\n".join(retrieved)

    # Ask OpenAI model
    prompt = f"""
    You are a helpful assistant. 
    Use the following context to answer the user's question.

    Context:
    {context}

    Question: {query}

    Answer:
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",  # or "gpt-4o-mini"
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content

# -----------------
# 4. Example usage
# -----------------
user_query = "What is FAISS and how does it help in chatbots?"
answer = chatbot(user_query)

print("\nUser:", user_query)
print("Bot:", answer)