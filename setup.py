#!/usr/bin/env python3
"""
Quick Setup Script for AI News Intelligence Engine
Run this script first to set up the environment
"""

import subprocess
import sys
import os

def setup():
    print("=" * 60)
    print("🚀 AI News Intelligence & Summarization Engine")
    print("=" * 60)
    print()
    
    # Step 1: Create virtual environment
    print("Step 1️⃣ : Creating virtual environment...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Virtual environment created")
    except subprocess.CalledProcessError:
        print("⚠️ Virtual environment creation failed, continuing...")
    
    # Step 2: Activate virtual environment
    print("\nStep 2️⃣ : Installing dependencies...")
    pip_cmd = [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
    
    try:
        subprocess.run(pip_cmd, check=True)
        print("✅ Dependencies installed")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Step 3: Download NLTK data
    print("\nStep 3️⃣ : Downloading NLTK data...")
    try:
        subprocess.run([
            sys.executable, "-c",
            "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
        ], check=True)
        print("✅ NLTK data downloaded")
    except subprocess.CalledProcessError:
        print("⚠️ NLTK data download failed (optional)")
    
    print()
    print("=" * 60)
    print("✨ Setup Complete!")
    print("=" * 60)
    print()
    print("📋 Next Steps:")
    print("1. Activate virtual environment:")
    print("   - Windows: venv\\Scripts\\activate")
    print("   - macOS/Linux: source venv/bin/activate")
    print()
    print("2. Run the application:")
    print("   streamlit run app.py")
    print()
    print("3. Open browser to http://localhost:8501")
    print()
    print("=" * 60)

if __name__ == "__main__":
    setup()
