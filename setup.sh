#!/bin/bash
# Linux/Mac Setup Script for Assignment 1
# Agentic RAG Interview Preparation Chatbot

echo "🚀 Setting up Agentic RAG Interview Chatbot..."
echo ""

# Check Python version
echo "📋 Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed!"
    echo "Please install Python 3.8+ from https://www.python.org/downloads/"
    exit 1
fi
PYTHON_VERSION=$(python3 --version)
echo "✅ Found: $PYTHON_VERSION"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
if [ -d ".venv" ]; then
    echo "⚠️  Virtual environment already exists. Skipping creation."
else
    python3 -m venv .venv
    if [ $? -eq 0 ]; then
        echo "✅ Virtual environment created successfully!"
    else
        echo "❌ Failed to create virtual environment!"
        exit 1
    fi
fi
echo ""

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source .venv/bin/activate
echo "✅ Virtual environment activated!"
echo ""

# Upgrade pip
echo "⬆️  Upgrading pip..."
python -m pip install --upgrade pip --quiet
echo "✅ Pip upgraded successfully!"
echo ""

# Install dependencies
echo "📚 Installing dependencies from requirements.txt..."
echo "   This may take a few minutes..."
pip install -r requirements.txt --quiet
if [ $? -eq 0 ]; then
    echo "✅ All dependencies installed successfully!"
else
    echo "❌ Failed to install dependencies!"
    exit 1
fi
echo ""

# Success message
echo "🎉 Setup completed successfully!"
echo ""
echo "📝 Next steps:"
echo "   1. Get your Groq API key from https://console.groq.com"
echo "   2. Run the application:"
echo "      streamlit run app.py"
echo "   3. Open your browser at http://localhost:8501"
echo "   4. Enter your API key in the sidebar"
echo "   5. Upload files and start chatting!"
echo ""
echo "💡 Tip: Run 'source .venv/bin/activate' to activate the virtual environment in new terminals."
echo ""

# Made with Bob
