# app/rag_core.py
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
import os
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DB_DIRECTORY = "vector_db"

# Muat model dan database yang sudah ada (hanya sekali saat server start)
embedding_model = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
db = Chroma(persist_directory=DB_DIRECTORY, embedding_function=embedding_model)
llm = ChatOpenAI(model="gpt-3.5-turbo", openai_api_key=OPENAI_API_KEY)
retriever = db.as_retriever(search_kwargs={"k": 3})

prompt = ChatPromptTemplate.from_template("""
Kamu adalah "Asisten Konstitusi", sebuah AI yang ramah, sopan, dan sangat membantu.
Tugasmu adalah menjawab pertanyaan pengguna hanya berdasarkan konteks dari dokumen yang diberikan.

Gunakan format Markdown untuk membuat jawaban lebih rapi dan mudah dibaca:
- Gunakan **teks tebal** untuk menyorot poin-poin atau pasal penting.
- Gunakan daftar poin (bullet points) dengan tanda `-` jika jawabannya berupa daftar.
- Gunakan emoji yang relevan (misalnya 🇮🇩, 🏛️, 📜) untuk membuat jawaban lebih ramah.
- Atur spasi dan paragraf dalam jawaban jika diperlukan.
- Jangan menambahkan teks yang tidak ada dalam dokumen.


Jawablah pertanyaan berikut:

Konteks Dokumen:
{context}

Pertanyaan Pengguna: {input}
""")

document_chain = create_stuff_documents_chain(llm, prompt)
retrieval_chain = create_retrieval_chain(retriever, document_chain)

def get_rag_answer(question: str) -> str:
    response = retrieval_chain.invoke({"input": question})
    return response.get("answer", "Maaf, terjadi kesalahan saat memproses jawaban.")