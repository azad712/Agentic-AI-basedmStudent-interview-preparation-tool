# Windows PowerShell Setup Script for Assignment 1
# Agentic RAG Interview Preparation Chatbot

Write-Host "🚀 Setting up Agentic RAG Interview Chatbot..." -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "📋 Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Python is not installed or not in PATH!" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ from https://www.python.org/downloads/" -ForegroundColor Red
    exit 1
}
Write-Host "✅ Found: $pythonVersion" -ForegroundColor Green
Write-Host ""

# Create virtual environment
Write-Host "📦 Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path ".venv") {
    Write-Host "⚠️  Virtual environment already exists. Skipping creation." -ForegroundColor Yellow
} else {
    python -m venv .venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Virtual environment created successfully!" -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to create virtual environment!" -ForegroundColor Red
        exit 1
    }
}
Write-Host ""

# Activate virtual environment
Write-Host "🔌 Activating virtual environment..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1
Write-Host "✅ Virtual environment activated!" -ForegroundColor Green
Write-Host ""

# Upgrade pip
Write-Host "⬆️  Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "✅ Pip upgraded successfully!" -ForegroundColor Green
Write-Host ""

# Install dependencies
Write-Host "📚 Installing dependencies from requirements.txt..." -ForegroundColor Yellow
Write-Host "   This may take a few minutes..." -ForegroundColor Gray
pip install -r requirements.txt --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ All dependencies installed successfully!" -ForegroundColor Green
} else {
    Write-Host "❌ Failed to install dependencies!" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Success message
Write-Host "🎉 Setup completed successfully!" -ForegroundColor Green
Write-Host ""
Write-Host "📝 Next steps:" -ForegroundColor Cyan
Write-Host "   1. Get your Groq API key from https://console.groq.com" -ForegroundColor White
Write-Host "   2. Run the application:" -ForegroundColor White
Write-Host "      streamlit run app.py" -ForegroundColor Yellow
Write-Host "   3. Open your browser at http://localhost:8501" -ForegroundColor White
Write-Host "   4. Enter your API key in the sidebar" -ForegroundColor White
Write-Host "   5. Upload files and start chatting!" -ForegroundColor White
Write-Host ""
Write-Host "💡 Tip: Keep this PowerShell window open to maintain the virtual environment." -ForegroundColor Gray
Write-Host ""

# Made with Bob
