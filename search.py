from sentence_transformers import SentenceTransformer
from db import supabase

model = SentenceTransformer("all-MiniLM-L6-v2")

question = input("Ask your question:  ")

query_embedding = model.encode(question).tolist()

result = supabase.rpc(
    "match_documents",
    {
        "query_embedding": query_embedding,
        "match_count": 3
    }
).execute()

# print(result.data)   # Debug

context = "\n".join(
    row["content"] for row in result.data
)