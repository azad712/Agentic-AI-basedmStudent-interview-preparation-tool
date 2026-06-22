# 🚀 Quick Start Guide

## Step 1: Create a Virtual Environment and Install Dependencies
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Step 2: Get Your Groq API Key
1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up or log in
3. Navigate to API Keys
4. Create a new API key
5. Copy the key (you'll need it in the app)

## Step 3: Run the Application
```bash
.\.venv\Scripts\streamlit.exe run app.py
```

## Step 4: Use the Application

### In the Sidebar:
1. **Enter your Groq API Key** in the password field
2. **Upload your files** (PDF, TXT, or XLSX containing interview questions)
3. **Click "🚀 Ingest Files"** to process and store them in the vector database

### In the Chat:
Ask questions like:
- "What Python questions were asked in Epicor interviews?"
- "What topics are covered in the interview questions?" (triggers categorization)
- "Generate MCQs on SQL concepts" (triggers MCQ generator)

## 🎯 Query Types

### 1. Regular Questions (Retrieval Agent)
- "Show me OOP questions"
- "What are common data structure questions?"
- "Tell me about SQL interview questions"

### 2. Topic Analysis (Categorization Agent)
Use keywords: topic, category, classify, subjects
- "What topics are covered?"
- "Categorize the questions by subject"
- "What subjects are tested?"

### 3. Practice Questions (MCQ Agent)
Use keywords: mcq, quiz, multiple choice, generate questions
- "Generate MCQs on Python"
- "Create a quiz on databases"
- "Make multiple choice questions on OOP"

## 📁 Sample Data

If you don't have interview question files, you can:
1. Extract the `data-20260613T065738Z-3-001.zip` file in the directory
2. Use any of the extracted files
3. Or create your own files in supported formats

## ⚠️ Troubleshooting

### "No relevant information found"
- Make sure you've uploaded and ingested files first
- Check that your files contain text content

### "Error: API key not found"
- Enter your Groq API key in the sidebar
- Make sure it's valid and active

### App won't start
- Ensure all packages are installed: `pip list | grep streamlit`
- Check Python version: `python --version` (needs 3.8+)

## 🎉 You're Ready!

Once the installation completes, run:
```bash
.\.venv\Scripts\streamlit.exe run app.py
```

The app will open in your browser at `http://localhost:8501`
