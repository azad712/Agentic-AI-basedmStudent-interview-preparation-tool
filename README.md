# 🤖 Agentic RAG Interview Preparation Chatbot

An intelligent chatbot powered by Agentic RAG (Retrieval-Augmented Generation) that helps students prepare for technical interviews by answering questions, categorizing topics, and generating practice MCQs.

## 🌟 Features

- **📚 Multi-Format Document Support**: Upload and process PDF, TXT, and XLSX files
- **🔍 Intelligent Retrieval**: Semantic search using ChromaDB vector database
- **🤖 Three Specialized Agents**:
  - **Retrieval Agent**: Answers specific questions using retrieved context
  - **Categorization Agent**: Analyzes and categorizes interview topics
  - **MCQ Generator Agent**: Creates practice multiple-choice questions
- **🎯 Smart Routing**: Automatically selects the appropriate agent based on query intent
- **💬 Interactive Chat Interface**: Built with Streamlit for easy interaction
- **⚡ Fast LLM Inference**: Powered by Groq's llama-3.3-70b-versatile model

## 🏗️ Architecture

```
Files (PDF/TXT/XLSX)
        ↓
  Document Loader → Chunking → Embeddings (all-MiniLM-L6-v2)
        ↓
     ChromaDB (vector store)
        ↓
  Agentic Router (Retrieval | Categorizer | MCQ Generator)
        ↓
  LLM — llama-3.3-70b-versatile via Groq API
        ↓
  Streamlit Chat Interface
```

## 📋 Prerequisites

- Python 3.8 or higher
- Groq API key (get it from [console.groq.com](https://console.groq.com))
- (Optional) ngrok account for public deployment

## 🚀 Installation

### 1. Clone or Download the Repository

```bash
cd "C:/Users/Admin/Desktop/CMRIT_Content/AGENTIC AI TYL/Assignment 1"
```

### 2. Create and Use a Virtual Environment

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Set Up API Key

Get your Groq API key from [https://console.groq.com](https://console.groq.com) and either:

**Option A**: Set as environment variable
```bash
# Windows
set GROQ_API_KEY=your-api-key-here

# Linux/Mac
export GROQ_API_KEY=your-api-key-here
```

**Option B**: Enter directly in the Streamlit app sidebar

## 💻 Usage

### Running the Jupyter Notebook

1. Open the notebook:
```bash
jupyter notebook Agentic_AI_Assignment_1.ipynb
```

2. Run cells sequentially to:
   - Install dependencies
   - Import libraries
   - Implement all functions
   - Test individual components
   - Generate the Streamlit app

### Running the Streamlit App

1. Start the app:
```bash
.\.venv\Scripts\streamlit.exe run app.py
```

2. Open your browser to `http://localhost:8501`

3. In the sidebar:
   - Enter your Groq API key
   - Upload your interview question files (PDF, TXT, or XLSX)
   - Click "🚀 Ingest Files"

4. Start chatting! Try queries like:
   - "What Python questions were asked in Epicor interviews?"
   - "What topics are covered in the interview questions?"
   - "Generate MCQs on SQL concepts"

## 📝 Example Queries

### Retrieval Agent (Default)
- "What OOP questions are asked in company interviews?"
- "Show me SQL queries asked in interviews"
- "What are common data structure questions?"

### Categorization Agent
- "What topics are covered in the interview questions?"
- "Categorize the questions by subject"
- "What subjects are tested in interviews?"

### MCQ Generator Agent
- "Generate MCQs on Python"
- "Create a quiz on database concepts"
- "Make multiple choice questions on OOP"

## 🗂️ Project Structure

```
AGENTIC AI TYL/
├── Agentic_AI_Assignment_1.ipynb    # Main Jupyter notebook with all code
├── Agentic_AI_Assignment_1.pdf      # Assignment guidelines
├── Assignments_Overview.pdf         # Overview document
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── app.py                          # Generated Streamlit application
└── chroma_db/                      # ChromaDB persistent storage (created on first run)
```

## 🔧 Configuration

### Embedding Model
- Default: `all-MiniLM-L6-v2` (384 dimensions)
- Can be changed in the code to other sentence-transformers models

### LLM Model
- Default: `llama-3.3-70b-versatile` via Groq
- Temperature: 0.3 (for consistent responses)
- Max tokens: 2048

### Chunking Parameters
- Chunk size: 500 characters
- Overlap: 100 characters
- Separators: `\n\n`, `\n`, ` `, ``

### Retrieval
- Default top_k: 5 documents for retrieval agent
- Categorization agent: 8 documents for better context

## 🐛 Troubleshooting

### "No module named 'fitz'"
```bash
pip install pymupdf
```

### "API key not found"
Make sure you've set the `GROQ_API_KEY` environment variable or entered it in the Streamlit sidebar.

### "ChromaDB collection is empty"
Upload and ingest files first using the sidebar before asking questions.

### PDF extraction issues
If PyMuPDF fails, the code automatically falls back to pdfplumber. Ensure both are installed.

## 📊 Performance Tips

1. **Chunk Size**: Smaller chunks (300-500) work better for specific questions
2. **Top-k**: Increase for broader context, decrease for focused answers
3. **Temperature**: Lower (0.1-0.3) for factual answers, higher (0.5-0.7) for creative responses
4. **File Format**: XLSX files with structured columns work best for interview questions

## 🎓 Assignment Checklist

- [x] All three file types load correctly (XLSX, TXT, PDF)
- [x] ChromaDB is populated and functional
- [x] Retrieval function returns relevant chunks
- [x] All three agents produce meaningful output
- [x] Router correctly directs to the right agent
- [x] Streamlit app is functional
- [x] requirements.txt created
- [x] README.md with setup instructions

## 📚 Technologies Used

- **Streamlit**: Web interface
- **ChromaDB**: Vector database
- **Sentence Transformers**: Text embeddings
- **LangChain**: LLM orchestration
- **Groq**: Fast LLM inference
- **PyMuPDF & pdfplumber**: PDF parsing
- **Pandas**: Excel file processing

## 🤝 Contributing

This is an academic assignment. For improvements or issues, please contact the course instructor.

## 📄 License

This project is created for educational purposes as part of the CMRIT Agentic AI course.

## 👨‍💻 Author

Created as part of CMRIT Agentic AI Assignment 1

## 🙏 Acknowledgments

- CMRIT Faculty for the assignment guidelines
- Groq for providing fast LLM inference
- Open-source community for the amazing tools

---

**Note**: Remember to never commit your API keys to version control. Use environment variables or secrets management.
