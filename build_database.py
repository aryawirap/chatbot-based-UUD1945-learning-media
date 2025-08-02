import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma

# --- Definisikan Path ---
PDF_PATH = "data/uud1945.pdf"
DB_DIRECTORY = "vector_db"

def build_db():
    print("Memulai proses build database vektor...")

    # 1. Muat dokumen PDF
    print(f"Memuat dokumen dari: {PDF_PATH}")
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    # 2. Pecah teks menjadi chunks
    print("Memecah dokumen menjadi potongan teks (chunks)...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = text_splitter.split_documents(documents)
    
    # 3. Buat embedding dan simpan ke ChromaDB
    print("Membuat embedding dan menyimpan ke database...")
    embedding_model = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    
    db = Chroma.from_documents(chunks, embedding_model, persist_directory=DB_DIRECTORY)
    
    print(f"Database berhasil dibuat di folder '{DB_DIRECTORY}'.")

if __name__ == '__main__':
    build_db()