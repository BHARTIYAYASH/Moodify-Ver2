# Installation Guide

This guide will walk you through installing Moodify on your system.

## Prerequisites

Before installing Moodify, ensure you have:

- Python 3.7 or higher installed
- A webcam connected to your computer
- An internet connection
- Git (for cloning the repository)

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/BHARTIYAYASH/Moodify.git
cd Moodify
```

### 2. Create a Virtual Environment

It's recommended to use a virtual environment to avoid conflicts with other Python projects:

```bash
# On Windows
python -m venv moodify_env
moodify_env\Scripts\activate

# On macOS/Linux
python3 -m venv moodify_env
source moodify_env/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Get Weather API Key

Moodify uses the OpenWeatherMap API to fetch weather data:

1. Go to [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Get your API key
4. Replace the API key in `config/config.py`:

```python
WEATHER_API_KEY = 'your_api_key_here'
```

### 5. Verify Installation

Run the verification script to ensure everything is set up correctly:

```bash
python verify_installation.py
```

## Platform-Specific Instructions

### Windows

On Windows, you might need to install additional build tools for some dependencies:

```bash
pip install cmake
```

### macOS

On macOS, you might need to install Xcode command line tools:

```bash
xcode-select --install
```

### Linux

On Linux, you might need to install system dependencies:

```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install python3-dev cmake build-essential

# CentOS/RHEL
sudo yum install python3-devel cmake gcc gcc-c++
```

## Troubleshooting

### Common Issues

1. **Permission Denied**: Run your terminal as administrator on Windows or use `sudo` on Linux/macOS
2. **Package Not Found**: Ensure you're in the project directory and the virtual environment is activated
3. **Build Errors**: Install required build tools as mentioned above

### Dependency Issues

If you encounter issues with specific dependencies:

```bash
# Try installing them individually
pip install opencv-python
pip install deepface
pip install tensorflow
```

## Next Steps

After successful installation, proceed to the [Quick Start Guide](quickstart.md) to learn how to use Moodify.