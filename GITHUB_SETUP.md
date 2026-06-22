# 📦 GitHub Setup Guide

This guide will help you push Assignment 1 to GitHub and clone it on another machine.

## 🎯 Part 1: Push to GitHub (Current Machine)

### Step 1: Initialize Git Repository

```bash
cd "C:/Users/Admin/Desktop/CMRIT_Content/AGENTIC AI TYL/Assignment 1"
git init
```

### Step 2: Add Files to Git

```bash
git add .
git status
```

**Verify that sensitive files are NOT included:**
- ✅ `.venv/` should be ignored
- ✅ `chroma_db/` should be ignored
- ✅ No API keys should be visible

### Step 3: Create Initial Commit

```bash
git commit -m "Initial commit: Agentic RAG Interview Chatbot"
```

### Step 4: Create GitHub Repository

1. Go to [https://github.com/new](https://github.com/new)
2. Repository name: `agentic-rag-interview-chatbot` (or your choice)
3. Description: "AI-powered interview preparation chatbot using RAG"
4. Choose **Public** or **Private**
5. **DO NOT** initialize with README (we already have one)
6. Click "Create repository"

### Step 5: Link and Push to GitHub

```bash
# Replace <your-username> with your GitHub username
git remote add origin https://github.com/<your-username>/agentic-rag-interview-chatbot.git
git branch -M main
git push -u origin main
```

### Step 6: Verify Upload

1. Go to your GitHub repository URL
2. Verify these files are present:
   - ✅ `app.py`
   - ✅ `requirements.txt`
   - ✅ `README.md`
   - ✅ `DEPLOYMENT.md`
   - ✅ `setup.ps1` and `setup.sh`
   - ✅ `.gitignore`
3. Verify these are **NOT** present:
   - ❌ `.venv/`
   - ❌ `chroma_db/`
   - ❌ Any API keys

## 🚀 Part 2: Clone on Another Machine

### Step 1: Install Prerequisites

**Windows:**
- Install Python 3.8+ from [python.org](https://www.python.org/downloads/)
- Install Git from [git-scm.com](https://git-scm.com/downloads)

**Linux/Mac:**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip python3-venv git

# macOS (with Homebrew)
brew install python git
```

### Step 2: Clone Repository

```bash
# Navigate to desired location
cd ~/Desktop  # or any directory

# Clone the repository
git clone https://github.com/<your-username>/agentic-rag-interview-chatbot.git
cd agentic-rag-interview-chatbot
```

### Step 3: Run Setup Script

**Windows (PowerShell):**
```powershell
# If you get execution policy error, run this first:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Run setup
.\setup.ps1
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

### Step 4: Get Groq API Key

1. Visit [https://console.groq.com](https://console.groq.com)
2. Sign up or log in
3. Go to API Keys section
4. Create a new API key
5. Copy the key (you'll need it in the app)

### Step 5: Run the Application

**Windows:**
```powershell
.\.venv\Scripts\Activate.ps1
streamlit run app.py
```

**Linux/Mac:**
```bash
source .venv/bin/activate
streamlit run app.py
```

### Step 6: Use the Application

1. Browser opens at `http://localhost:8501`
2. Enter your Groq API key in the sidebar
3. Upload interview question files
4. Click "🚀 Ingest Files"
5. Start asking questions!

## 🔄 Updating Code

### On Original Machine (After Changes)

```bash
git add .
git commit -m "Description of changes"
git push origin main
```

### On Another Machine (Pull Updates)

```bash
git pull origin main
# If dependencies changed:
pip install -r requirements.txt
```

## 📋 Quick Reference Commands

### Git Commands
```bash
git status              # Check status
git add .              # Stage all changes
git commit -m "msg"    # Commit changes
git push               # Push to GitHub
git pull               # Pull from GitHub
git log --oneline      # View commit history
```

### Virtual Environment
```bash
# Windows
.\.venv\Scripts\Activate.ps1    # Activate
deactivate                       # Deactivate

# Linux/Mac
source .venv/bin/activate        # Activate
deactivate                       # Deactivate
```

### Streamlit
```bash
streamlit run app.py                    # Run on default port
streamlit run app.py --server.port 8502 # Run on custom port
```

## 🐛 Troubleshooting

### Issue: "Permission denied" on setup.sh
```bash
chmod +x setup.sh
./setup.sh
```

### Issue: "Execution of scripts is disabled" (Windows)
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Git asks for credentials repeatedly
```bash
# Use credential helper
git config --global credential.helper store
```

### Issue: Large files won't push
```bash
# Check file sizes
git ls-files -s | awk '{print $4, $2}' | sort -n

# If needed, use Git LFS for large files
git lfs install
git lfs track "*.xlsx"
```

## 🔐 Security Best Practices

1. **Never commit API keys**
   - Use environment variables
   - Use `.env` files (add to `.gitignore`)
   - Use GitHub Secrets for CI/CD

2. **Review before pushing**
   ```bash
   git status
   git diff
   ```

3. **Use .gitignore properly**
   - Already configured in the project
   - Prevents sensitive data from being committed

4. **Rotate API keys**
   - If accidentally committed, rotate immediately
   - Use `git filter-branch` to remove from history

## 📊 Repository Structure

```
agentic-rag-interview-chatbot/
├── .gitignore                      # Git ignore rules
├── README.md                       # Main documentation
├── DEPLOYMENT.md                   # Deployment guide
├── GITHUB_SETUP.md                 # This file
├── QUICKSTART.md                   # Quick start guide
├── setup.ps1                       # Windows setup script
├── setup.sh                        # Linux/Mac setup script
├── requirements.txt                # Python dependencies
├── app.py                          # Main application
├── Agentic_AI_Assignment_1.ipynb  # Jupyter notebook
├── Agentic_AI_Assignment_1.pdf    # Assignment PDF
└── ISE PTQB 2024-2025.xlsx        # Sample data
```

## ✅ Checklist

### Before Pushing to GitHub
- [ ] Removed all API keys from code
- [ ] `.gitignore` is properly configured
- [ ] Virtual environment is not included
- [ ] Database files are not included
- [ ] README.md is complete and accurate
- [ ] All scripts are tested

### After Cloning on New Machine
- [ ] Python 3.8+ installed
- [ ] Git installed
- [ ] Repository cloned successfully
- [ ] Setup script executed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Groq API key obtained
- [ ] Application runs successfully

## 🎉 Success!

You should now have:
- ✅ Code on GitHub
- ✅ Easy deployment on any machine
- ✅ Automated setup process
- ✅ Comprehensive documentation

---

**Need Help?** Check the other documentation files:
- `README.md` - Full project documentation
- `DEPLOYMENT.md` - Detailed deployment guide
- `QUICKSTART.md` - Quick start instructions