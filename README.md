# Moodify - Emotion & Weather Based Music Recommendation System

[![Python](https://img.shields.io/badge/Python-3.7%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)]()

Moodify is an intelligent music recommendation system that suggests songs based on your current emotional state and local weather conditions. Using advanced computer vision and machine learning techniques, Moodify detects your emotions in real-time through your webcam and combines this with weather data to provide personalized music recommendations.

## 🎵 Features

- **Real-time Emotion Detection**: Uses DeepFace and OpenCV to detect emotions from webcam feed
- **Weather Integration**: Fetches current weather data using OpenWeatherMap API
- **Smart Recommendations**: Combines emotion and weather data for personalized song suggestions
- **YouTube Integration**: Directly opens recommended songs on YouTube
- **Modern UI**: Clean, intuitive interface with real-time feedback
- **Comprehensive Testing**: Includes unit tests and performance evaluation
- **Training Framework**: Allows for model training and evaluation with custom datasets

## 🖼️ Demo

![Moodify Demo](images/moodify_demo.png)

## 📁 Project Structure

```
moodify/
├── config/                   # Configuration files
│   ├── __init__.py
│   └── config.py            # Main configuration
├── utils/                   # Utility functions
│   ├── __init__.py
│   └── song_database.py     # Song recommendation database
├── training/                # Training and evaluation
│   ├── __init__.py
│   ├── emotion_trainer.py   # Enhanced training module
│   ├── dataset/             # Your emotion datasets go here
│   ├── models/              # Trained models (auto-created)
│   └── results/             # Training results (auto-created)
├── testing/                 # Testing framework
│   ├── __init__.py
│   └── test_moodify.py      # Comprehensive tests
├── moodify_enhanced.py      # Enhanced main application
├── Moodify.py              # Original application
├── Moodify_Modern.py       # Modern UI version
├── requirements.txt        # Dependencies
├── .gitignore              # Git ignore file
└── README.md               # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- A webcam
- Internet connection (for weather API and YouTube)
- OpenWeatherMap API key (free)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/BHARTIYAYASH/Moodify.git
   cd Moodify
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv moodify_env
   source moodify_env/bin/activate  # On Windows: moodify_env\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Get Weather API Key**:
   - Go to [OpenWeatherMap](https://openweathermap.org/api)
   - Sign up for a free account
   - Get your API key
   - Replace the API key in `config/config.py`:
     ```python
     WEATHER_API_KEY = 'your_api_key_here'
     ```

### Usage

1. **Run the application**:
   ```bash
   python moodify_enhanced.py
   ```

2. **Workflow**:
   - Click "Start Video" to begin camera feed
   - Position your face in the camera view
   - Click "Detect Emotion" to analyze your current emotion
   - Enter your city name and click "Get Weather" to fetch weather data
   - Click "Recommend Song" to get a music recommendation based on your emotion and weather

## 🎯 Which Files to Use

### For Main Application:
- **Recommended**: `moodify_enhanced.py` (Enhanced version with better UI and error handling)
- **Alternative**: `Moodify.py` (Original version)
- **Modern UI**: `Moodify_Modern.py` (Latest UI enhancements)

### For Training/Testing:
- **Training**: `training/emotion_trainer.py` (Enhanced training with comprehensive evaluation)
- **Testing**: `testing/test_moodify.py` (Comprehensive test suite)

## 📊 Training Your Model

If you want to train the emotion detection model with your own dataset:

1. **Prepare your dataset** with the following structure:
   ```
   your_dataset/
   ├── angry/
   │   ├── image1.jpg
   │   ├── image2.png
   │   └── ...
   ├── happy/
   │   ├── image1.jpg
   │   └── ...
   └── ... (other emotions)
   ```

2. **Run training**:
   ```bash
   python -m training.emotion_trainer --dataset "path/to/your/dataset"
   ```

## 🧪 Testing

Run the comprehensive test suite:
```bash
python -m testing.test_moodify
```

## 🔧 Configuration

### Main Configuration (`config/config.py`)

```python
# Weather API Configuration
WEATHER_API_KEY = 'your_api_key_here'  # Replace with your OpenWeatherMap API key

# Emotion Detection Configuration
DEEPFACE_BACKEND = 'retinaface'  # Options: opencv, retinaface, mtcnn, ssd, dlib
DEEPFACE_MODEL = 'VGG-Face'      # Options: VGG-Face, Facenet, OpenFace, DeepFace

# UI Configuration
UI_THEME = {
    'bg_color': 'black',
    'fg_color': 'white',
    'button_bg': 'black',
    'button_fg': 'white'
}

# Camera Configuration
CAMERA_INDEX = 0        # 0 for default camera
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
```

## 🎨 Customization

### Song Database (`utils/song_database.py`)

The song database maps weather conditions and emotions to songs. You can customize it by:

1. Adding new songs to existing categories
2. Adding new weather conditions
3. Adding new emotions
4. Modifying the recommendation logic

## 📈 Evaluation and Metrics

After training, you'll get:
- **Accuracy score**
- **Confusion matrix**
- **Per-class metrics** (precision, recall, F1-score)
- **Processing time statistics**
- **Visualizations** (plots and charts)

## 🎯 Usage Tips

### For Best Results:

1. **Good Lighting**: Ensure face is well-lit
2. **Clear View**: Face should be clearly visible
3. **Stable Camera**: Avoid shaky movements
4. **Internet Connection**: Required for weather API
5. **Valid City Names**: Use proper city names for weather

## 🔄 Development Workflow

### For Development:

1. Make changes to code
2. Run tests: `python -m testing.test_moodify`
3. Test manually with the app
4. Commit changes

## 📚 Dependencies

- **opencv-python**: Computer vision and video capture
- **deepface**: Pre-trained emotion recognition
- **tensorflow**: Deep learning backend
- **requests**: Weather API calls
- **Pillow**: Image processing
- **scikit-learn**: Model evaluation metrics
- **matplotlib/seaborn**: Visualization
- **tqdm**: Progress bars

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [DeepFace](https://github.com/serengil/deepface) for emotion detection
- [OpenWeatherMap](https://openweathermap.org/api) for weather data
- [OpenCV](https://opencv.org/) for computer vision utilities

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🐛 Troubleshooting

### Common Issues

1. **Camera Not Working**: Check available cameras with:
   ```bash
   python -c "import cv2; print([i for i in range(10) if cv2.VideoCapture(i).isOpened()])"
   ```

2. **DeepFace Model Download Issues**: 
   - First run might be slow (downloading models)
   - Ensure internet connection
   - Models are cached after first download

3. **Weather API Not Working**:
   - Check your API key in `config/config.py`
   - Verify internet connection
   - Check API quota limits

## 🎉 You're All Set!

Enjoy your personalized music recommendations with Moodify! 🎵