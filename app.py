import streamlit as st
import os
import shutil
import tempfile
from datetime import datetime
from pathlib import Path

# Import required libraries
import pandas as pd
import fitz
import pdfplumber
import chromadb
from sentence_transformers import SentenceTransformer
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.messages import SystemMessage, HumanMessage

APP_DIR = Path(__file__).resolve().parent
CHROMA_DB_DIR = APP_DIR / "chroma_db"
CHROMA_COLLECTION_NAME = "interview_qa"

# ── Page Configuration ──
st.set_page_config(
    page_title="Interview Prep Chatbot",
    page_icon="🤖",
    layout="wide"
)

# ── Session State Initialization ──
if "messages" not in st.session_state:
    st.session_state.messages = []

if "ingested" not in st.session_state:
    st.session_state.ingested = False

if "embedding_model" not in st.session_state:
    st.session_state.embedding_model = None

if "collection" not in st.session_state:
    st.session_state.collection = None

if "llm" not in st.session_state:
    st.session_state.llm = None

# ── Helper Functions ──

def load_xlsx(file_path: str) -> list[str]:
    results = []
    try:
        sheets_dict = pd.read_excel(file_path, sheet_name=None)
        for sheet_name, df in sheets_dict.items():
            df = df.dropna(how='all').fillna('')
            for idx, row in df.iterrows():
                row_text_parts = [f"{col}: {val}" for col, val in row.items() if val and str(val).strip()]
                if row_text_parts:
                    results.append("\n".join(row_text_parts))
    except Exception as e:
        st.error(f"Error loading {file_path}: {e}")
    return results

def load_txt(file_path: str) -> str:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except UnicodeDecodeError:
        with open(file_path, 'r', encoding='latin-1') as f:
            lines = f.readlines()
    return "\n".join([line.strip() for line in lines if line.strip()])

def load_pdf_pymupdf(file_path: str) -> str:
    pages_text = []
    try:
        doc = fitz.open(file_path)
        for i in range(len(doc)):
            text = doc.load_page(i).get_text("text")
            if text.strip():
                pages_text.append(f"--- Page {i+1} ---\n{text}")
        doc.close()
    except Exception as e:
        st.error(f"Error loading PDF: {e}")
    return "\n".join(pages_text)

def load_documents(file_paths: list[str]) -> list[str]:
    all_texts = []
    for path in file_paths:
        ext = Path(path).suffix.lower()
        if ext == '.xlsx':
            all_texts.extend(load_xlsx(path))
        elif ext == '.txt':
            txt = load_txt(path)
            if txt.strip():
                all_texts.append(txt)
        elif ext == '.pdf':
            pdf = load_pdf_pymupdf(path)
            if pdf.strip():
                all_texts.append(pdf)
    return all_texts

def chunk_texts(texts: list[str], chunk_size: int = 500, overlap: int = 100) -> list[str]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = []
    for text in texts:
        if text.strip():
            chunks.extend(splitter.split_text(text))
    return chunks

def ingest_chunks(chunks: list[str], embedding_model, collection):
    if not chunks:
        return
    embeddings = embedding_model.encode(chunks, show_progress_bar=False)
    current_count = collection.count()
    ids = [f"chunk_{current_count + i}" for i in range(len(chunks))]
    collection.add(documents=chunks, embeddings=embeddings.tolist(), ids=ids)

def get_chroma_collection():
    try:
        client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))
        return client.get_or_create_collection(CHROMA_COLLECTION_NAME)
    except Exception as e:
        if "collections.topic" not in str(e):
            raise

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = CHROMA_DB_DIR.with_name(f"{CHROMA_DB_DIR.name}_backup_{timestamp}")
        if CHROMA_DB_DIR.exists():
            shutil.move(str(CHROMA_DB_DIR), str(backup_dir))
        st.warning(
            "Existing ChromaDB storage used an incompatible schema. "
            f"Backed it up to {backup_dir.name} and created a fresh database."
        )

        client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))
        return client.get_or_create_collection(CHROMA_COLLECTION_NAME)

def retrieve(query: str, embedding_model, collection, top_k: int = 5) -> list[str]:
    query_embedding = embedding_model.encode([query]).tolist()
    results = collection.query(query_embeddings=query_embedding, n_results=top_k)
    return results["documents"][0] if results["documents"] else []

def call_llm(system_prompt: str, user_message: str, llm) -> str:
    try:
        messages = [SystemMessage(content=system_prompt), HumanMessage(content=user_message)]
        response = llm.invoke(messages)
        return response.content
    except Exception as e:
        return f"Error: {e}"

def retrieval_agent(query: str, embedding_model, collection, llm) -> str:
    context_chunks = retrieve(query, embedding_model, collection, top_k=5)
    if not context_chunks:
        return "No relevant information found. Please ingest documents first."
    context = "\n---\n".join(context_chunks)
    system_prompt = f"""You are an expert interview preparation assistant. Use ONLY the context below to answer.

Context:
{context}"""
    return call_llm(system_prompt, query, llm)

def categorization_agent(query: str, embedding_model, collection, llm) -> str:
    context_chunks = retrieve(query, embedding_model, collection, top_k=8)
    if not context_chunks:
        return "No relevant information found. Please ingest documents first."
    context = "\n---\n".join(context_chunks)
    system_prompt = f"""Analyze and categorize topics in the context. List categories with examples.

Context:
{context}"""
    return call_llm(system_prompt, query, llm)

def mcq_agent(query: str, embedding_model, collection, llm) -> str:
    context_chunks = retrieve(query, embedding_model, collection, top_k=5)
    if not context_chunks:
        return "No relevant information found. Please ingest documents first."
    context = "\n---\n".join(context_chunks)
    system_prompt = f"""Generate 5 MCQs with 4 options each and correct answers.

Context:
{context}"""
    return call_llm(system_prompt, query, llm)

def route_query(query: str, embedding_model, collection, llm) -> str:
    query_lower = query.lower()
    mcq_keywords = ["mcq", "quiz", "multiple choice", "generate questions", "test me"]
    category_keywords = ["topic", "category", "classify", "subjects", "categorize"]
    
    if any(kw in query_lower for kw in mcq_keywords):
        return mcq_agent(query, embedding_model, collection, llm)
    elif any(kw in query_lower for kw in category_keywords):
        return categorization_agent(query, embedding_model, collection, llm)
    else:
        return retrieval_agent(query, embedding_model, collection, llm)

# ── Sidebar: File Upload & Ingestion ──
with st.sidebar:
    st.title("📁 Upload Interview Files")
    
    # API Key input
    api_key = st.text_input("Groq API Key", type="password", help="Get your key from console.groq.com")
    if api_key:
        os.environ["GROQ_API_KEY"] = api_key
    
    uploaded_files = st.file_uploader(
        "Upload PDF, TXT, or XLSX files",
        type=["pdf", "txt", "xlsx"],
        accept_multiple_files=True
    )
    
    if st.button("🚀 Ingest Files"):
        if not api_key:
            st.error("Please enter your Groq API key first!")
        elif not uploaded_files:
            st.warning("Please upload files first!")
        else:
            with st.spinner("Ingesting documents..."):
                try:
                    # Initialize models if not done
                    if st.session_state.embedding_model is None:
                        st.session_state.embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
                    if st.session_state.collection is None:
                        st.session_state.collection = get_chroma_collection()
                    if st.session_state.llm is None:
                        st.session_state.llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)
                    
                    # Save uploaded files
                    temp_dir = tempfile.mkdtemp()
                    file_paths = []
                    for uploaded_file in uploaded_files:
                        file_path = os.path.join(temp_dir, uploaded_file.name)
                        with open(file_path, "wb") as f:
                            f.write(uploaded_file.getbuffer())
                        file_paths.append(file_path)
                    
                    # Process files
                    documents = load_documents(file_paths)
                    chunks = chunk_texts(documents)
                    ingest_chunks(chunks, st.session_state.embedding_model, st.session_state.collection)
                    
                    st.session_state.ingested = True
                    st.success(f"✅ Ingested {len(chunks)} chunks from {len(uploaded_files)} files!")
                except Exception as e:
                    st.error(f"Error: {e}")
    
    # Display collection info
    if st.session_state.collection is not None:
        st.divider()
        st.info(f"📊 Total documents: {st.session_state.collection.count()}")

# ── Main Chat Interface ──
st.title("🤖 Interview Preparation Chatbot")
st.caption("Powered by Agentic RAG + Groq llama-3.3-70b-versatile")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask a question about company interviews..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Check if ingested
    if not st.session_state.ingested:
        warning = "⚠️ Please upload and ingest files first using the sidebar."
        st.session_state.messages.append({"role": "assistant", "content": warning})
        with st.chat_message("assistant"):
            st.warning(warning)
    else:
        # Get response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = route_query(
                    prompt,
                    st.session_state.embedding_model,
                    st.session_state.collection,
                    st.session_state.llm
                )
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

# Made with Bob
