from langchain_community.document_loaders import PyPDFLoader
loader  = PyPDFLoader("parts.pdf")
docs = loader.load()