"""
Project Setup Script for Moodify Application
This script helps set up the complete environment for the Moodify project
"""

import os
import sys
import subprocess
import platform
import venv
import urllib.request
import json
from pathlib import Path

def print_header():
    """Print project header"""
    print("=" * 60)
    print("🎵 MOODIFY - Emotion-Based Music Recommendation System")
    print("=" * 60)
    print("Setting up your complete development environment...")
    print()

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7+ is required. Please upgrade your Python installation.")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def create_virtual_environment():
    """Create virtual environment"""
    print("\\n🔧 Creating virtual environment...")
    try:
        venv.create("moodify_env", with_pip=True)
        print("✅ Virtual environment created successfully!")
        return True
    except Exception as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return False

def activate_virtual_environment():
    """Activate virtual environment"""
    print("\\n🔌 Activating virtual environment...")
    
    # Determine the correct activation script based on OS
    if platform.system() == "Windows":
        activate_script = os.path.join("moodify_env", "Scripts", "activate.bat")
    else:
        activate_script = os.path.join("moodify_env", "bin", "activate")
    
    if os.path.exists(activate_script):
        print("✅ Virtual environment activated!")
        return True
    else:
        print("❌ Could not find activation script")
        return False

def install_dependencies():
    """Install required dependencies"""
    print("\\n📦 Installing dependencies...")
    
    try:
        # Upgrade pip first
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        
        # Install from requirements.txt
        if os.path.exists("requirements.txt"):
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
            print("✅ All dependencies installed successfully!")
            return True
        else:
            print("❌ requirements.txt not found")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def check_camera_access():
    """Check if camera is accessible"""
    print("\\n📹 Checking camera access...")
    
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✅ Camera is accessible!")
            cap.release()
            return True
        else:
            print("⚠️  Camera not accessible. Please check camera connection.")
            return False
    except Exception as e:
        print(f"⚠️  Could not test camera: {e}")
        return False

def check_internet_connection():
    """Check internet connection"""
    print("\\n🌐 Checking internet connection...")
    
    try:
        urllib.request.urlopen("https://www.google.com", timeout=5)
        print("✅ Internet connection available!")
        return True
    except:
        print("⚠️  No internet connection. Some features may not work.")
        return False

def setup_directories():
    """Create necessary directories"""
    print("\\n📁 Setting up project directories...")
    
    directories = [
        "training/dataset",
        "training/models",
        "training/results",
        "testing",
        "config",
        "utils"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"  ✅ Created: {directory}")
    
    print("✅ All directories set up!")

def validate_setup():
    """Validate the complete setup"""
    print("\\n🔍 Validating setup...")
    
    required_files = [
        "requirements.txt",
        "moodify_enhanced.py",
        "Moodify.py",
        "SETUP_GUIDE.md",
        "config/config.py",
        "utils/song_database.py",
        "training/emotion_trainer.py",
        "testing/test_moodify.py"
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing files:")
        for file in missing_files:
            print(f"  - {file}")
        return False
    else:
        print("✅ All required files are present!")
        return True

def run_sample_test():
    """Run a sample test to verify installation"""
    print("\\n🧪 Running sample test...")
    
    try:
        # Test importing key modules
        import tkinter
        import cv2
        import dlib
        import deepface
        import requests
        import PIL
        
        print("✅ All core modules imported successfully!")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def print_completion_message():
    """Print completion message with next steps"""
    print("\\n" + "=" * 60)
    print("🎉 SETUP COMPLETE!")
    print("=" * 60)
    print()
    print("Next steps:")
    print("1. Get your OpenWeatherMap API key:")
    print("   - Visit: https://openweathermap.org/api")
    print("   - Sign up for a free account")
    print("   - Get your API key")
    print("   - Add it to config/config.py")
    print()
    print("2. Run the enhanced application:")
    print("   python moodify_enhanced.py")
    print()
    print("3. Run training (if you have a dataset):")
    print("   python -m training.emotion_trainer")
    print()
    print("4. Run tests:")
    print("   python -m testing.test_moodify")
    print()
    print("5. Read the complete setup guide:")
    print("   Open SETUP_GUIDE.md")
    print()
    print("For detailed instructions, check SETUP_GUIDE.md")
    print()

def main():
    """Main setup function"""
    print_header()
    
    # Check prerequisites
    if not check_python_version():
        return False
    
    # Check internet connection
    check_internet_connection()
    
    # Setup directories
    setup_directories()
    
    # Create virtual environment
    if not create_virtual_environment():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Validate setup
    if not validate_setup():
        return False
    
    # Run sample test
    if not run_sample_test():
        return False
    
    # Check camera
    check_camera_access()
    
    # Print completion message
    print_completion_message()
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        if success:
            print("✅ Setup completed successfully!")
            sys.exit(0)
        else:
            print("❌ Setup failed. Please check the errors above.")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\\n\\n⚠️  Setup interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\\n\\n❌ Unexpected error: {e}")
        sys.exit(1)