from langchain_text_splitters import RecursiveCharacterTextSplitter
from pdfloader import docs
splitter  = RecursiveCharacterTextSplitter(
    chunk_size =200,
    chunk_overlap =50
)

chunks = splitter.split_documents(docs)