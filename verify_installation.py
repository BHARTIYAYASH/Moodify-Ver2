#!/usr/bin/env python3
"""
Moodify Installation Verification Script
Checks if all required dependencies are installed and working correctly
"""

import sys
import importlib

def check_python_version():
    """Check Python version compatibility"""
    print("Checking Python version...")
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        return False
    else:
        print(f"✅ Python {sys.version}")
        return True

def check_dependency(module_name, package_name=None, version=None):
    """Check if a dependency is installed"""
    if package_name is None:
        package_name = module_name
    
    try:
        module = importlib.import_module(module_name)
        if version and hasattr(module, '__version__'):
            print(f"✅ {package_name} ({module.__version__})")
        else:
            print(f"✅ {package_name}")
        return True
    except ImportError:
        print(f"❌ {package_name} - Not installed")
        return False

def main():
    """Main verification function"""
    print("🎵 Moodify Installation Verification")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    print("\nChecking dependencies...")
    
    # Core dependencies
    dependencies = [
        ("cv2", "opencv-python"),
        ("deepface", "deepface"),
        ("tensorflow", "tensorflow"),
        ("requests", "requests"),
        ("PIL", "Pillow"),
        ("sklearn", "scikit-learn"),
        ("matplotlib", "matplotlib"),
        ("seaborn", "seaborn"),
        ("tqdm", "tqdm"),
        ("numpy", "numpy"),
        ("pandas", "pandas"),
    ]
    
    all_good = True
    for module_name, package_name in dependencies:
        if not check_dependency(module_name, package_name):
            all_good = False
    
    print("\nChecking configuration files...")
    
    # Check configuration files
    import os
    config_files = [
        ("config/config.py", "Configuration file"),
        ("utils/song_database.py", "Song database"),
        ("requirements.txt", "Requirements file"),
    ]
    
    for file_path, description in config_files:
        if os.path.exists(file_path):
            print(f"✅ {description} ({file_path})")
        else:
            print(f"❌ {description} ({file_path}) - Missing")
            all_good = False
    
    print("\n" + "=" * 40)
    if all_good:
        print("🎉 All checks passed! Moodify is ready to use.")
        print("\nTo run the application:")
        print("  python moodify_enhanced.py")
    else:
        print("⚠️  Some checks failed. Please install missing dependencies.")
        print("\nTo install dependencies:")
        print("  pip install -r requirements.txt")

if __name__ == "__main__":
    main()