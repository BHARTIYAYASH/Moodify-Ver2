#!/usr/bin/env python3
"""
Moodify Setup Script
Helps users set up the Moodify project environment
"""

import os
import sys
import subprocess
import venv
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("Error: Python 3.7 or higher is required")
        return False
    return True

def create_virtual_environment():
    """Create virtual environment for the project"""
    print("Creating virtual environment...")
    try:
        venv.create("moodify_env", with_pip=True)
        print("Virtual environment created successfully!")
        return True
    except Exception as e:
        print(f"Error creating virtual environment: {e}")
        return False

def activate_virtual_environment():
    """Provide instructions to activate virtual environment"""
    if os.name == 'nt':  # Windows
        activate_script = "moodify_env\\Scripts\\activate"
        print(f"\nTo activate the virtual environment, run:")
        print(f"  {activate_script}")
    else:  # Unix/Linux/Mac
        activate_script = "source moodify_env/bin/activate"
        print(f"\nTo activate the virtual environment, run:")
        print(f"  {activate_script}")

def install_dependencies():
    """Install required dependencies"""
    print("\nInstalling dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        return False

def setup_weather_api():
    """Guide user to set up Weather API key"""
    print("\n" + "="*50)
    print("WEATHER API SETUP")
    print("="*50)
    print("To use the weather feature, you need an OpenWeatherMap API key:")
    print("1. Go to https://openweathermap.org/api")
    print("2. Sign up for a free account")
    print("3. Get your API key")
    print("4. Replace the API key in config/config.py:")
    print("   WEATHER_API_KEY = 'your_api_key_here'")
    print()

def main():
    """Main setup function"""
    print("🎵 Moodify Setup Script")
    print("="*50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    
    # Activate instructions
    activate_virtual_environment()
    
    # Install dependencies
    print("\nAfter activating the virtual environment, run this script again to install dependencies")
    print("or manually run the following commands:")
    print("  pip install --upgrade pip")
    print("  pip install -r requirements.txt")
    
    # Setup weather API
    setup_weather_api()
    
    print("Setup complete! 🎉")
    print("\nNext steps:")
    print("1. Activate the virtual environment")
    print("2. Install dependencies")
    print("3. Set up your Weather API key")
    print("4. Run the application: python moodify_enhanced.py")

if __name__ == "__main__":
    main()