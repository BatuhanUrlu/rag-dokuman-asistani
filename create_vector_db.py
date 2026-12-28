import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

# Kullanım: python create_vector_db.py [metin_dosyasi.txt]
document_path = Path(sys.argv[1] if len(sys.argv) > 1 else "ornek_dokuman.txt")

document = Document(
    page_content=document_path.read_text(encoding="utf-8"),
    metadata={"source": document_path.name, "type": "technical_document"},
)

text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100)
chunks = text_splitter.split_documents([document])

embeddings = GoogleGenerativeAIEmbeddings(model = "gemini-embedding-001")

vector_store = FAISS.from_documents(documents=chunks, embedding=embeddings)
vector_store.save_local("faiss_index")
