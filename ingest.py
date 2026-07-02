import hashlib
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

from db import supabase
import re

def clean_text(text: str) -> str:
    if not text:
        return ""

    # Remove NULL characters
    text = text.replace("\x00", "")

    # Remove other control characters (keep \n and \t)
    text = re.sub(r"[\x01-\x08\x0B\x0C\x0E-\x1F]", "", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()

# Load embedding model only once
model = SentenceTransformer("all-MiniLM-L6-v2")


def get_file_hash(file_path):
    """
    Generate SHA256 hash of the uploaded PDF
    """

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while True:
            data = f.read(8192)
            if not data:
                break
            sha256.update(data)

    return sha256.hexdigest()


def ingest_pdf(pdf_path):

    # -----------------------------
    # Calculate PDF Hash
    # -----------------------------
    pdf_hash = get_file_hash(pdf_path)

    # -----------------------------
    # Check if already indexed
    # -----------------------------
    result = (
        supabase.table("documents")
        .select("id")
        .eq("file_hash", pdf_hash)
        .limit(1)
        .execute()
    )

    if result.data:
        return "✅ This PDF is already indexed."

    # -----------------------------
    # Load PDF
    # -----------------------------
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    # -----------------------------
    # Split PDF
    # -----------------------------
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(docs)

    # -----------------------------
    # Store in Supabase
    # -----------------------------
   # -----------------------------
# Store in Supabase
# -----------------------------
    for index, chunk in enumerate(chunks):

    # Clean extracted text
     content = clean_text(chunk.page_content)

    # Skip empty chunks
     if not content:
        continue

    embedding = model.encode(content).tolist()

    page_number = chunk.metadata.get("page", 0)

    supabase.table("documents").insert({
        "file_name": os.path.basename(pdf_path),
        "file_hash": pdf_hash,
        "chunk_index": index,
        "page_number": page_number,
        "content": content,
        "embedding": embedding
    }).execute()

    return "✅ PDF uploaded and indexed successfully."