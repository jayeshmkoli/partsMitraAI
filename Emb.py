import hashlib

from sentence_transformers import SentenceTransformer

from Split import chunks
from db import supabase

PDF_PATH = "parts.pdf"


def get_file_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while True:
            data = f.read(8192)
            if not data:
                break
            sha256.update(data)

    return sha256.hexdigest()


pdf_hash = get_file_hash(PDF_PATH)

result = (
    supabase.table("documents")
    .select("id")
    .eq("file_hash", pdf_hash)
    .limit(1)
    .execute()
)

if result.data:
    print("✅ PDF already indexed.")
    exit()

print("Embedding Started...")

model = SentenceTransformer("all-MiniLM-L6-v2")

for i, chunk in enumerate(chunks):

    embedding = model.encode(chunk.page_content).tolist()

    supabase.table("documents").insert({

        "file_name": "parts.pdf",

        "file_hash": pdf_hash,

        "chunk_index": i,

        "content": chunk.page_content,

        "embedding": embedding

    }).execute()


print("✅ Embedding Completed Successfully.")