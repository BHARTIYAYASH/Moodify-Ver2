# Moodify - Complete Setup Guide

## 🎵 Emotion-Based Music Recommendation System

This guide will walk you through setting up the complete Moodify project, including training, testing, and running the main application.

## 📁 Project Structure

```
d:\archive (7)\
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
├── testTrain2.py           # Original training script
├── requirements.txt        # Dependencies
├── README.md               # Basic readme
└── SETUP_GUIDE.md          # This file
```

## 🚀 Quick Start

### Step 1: Create Virtual Environment

```powershell
# Navigate to your project directory
cd "d:\archive (7)"

# Create virtual environment
python -m venv moodify_env

# Activate virtual environment
moodify_env\Scripts\activate

# You should see (moodify_env) in your prompt
```

### Step 2: Install Dependencies

```powershell
# Upgrade pip first
pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt

# If you encounter issues with dlib, install these first:
pip install cmake
pip install dlib
```

### Step 3: Get Weather API Key

1. Go to [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Get your API key
4. Replace the API key in `config/config.py`:

```python
WEATHER_API_KEY = 'your_api_key_here'
```

### Step 4: Test Installation

```powershell
# Run the test suite to verify everything works
python -m testing.test_moodify
```

## 🎯 Which Files to Use

### For Main Application:
- **Use:** `moodify_enhanced.py` (Enhanced version with better UI and error handling)
- **Alternative:** `Moodify.py` (Original version)

### For Training/Testing:
- **Use:** `training/emotion_trainer.py` (Enhanced training with comprehensive evaluation)
- **Alternative:** `testTrain2.py` (Original testing script)

### For Testing:
- **Use:** `testing/test_moodify.py` (Comprehensive test suite)

## 📊 Training Your Model

### Option 1: Use Your Dataset Path

If you have your own emotion dataset:

```powershell
# Update the dataset path in training/emotion_trainer.py
# Then run training
python -m training.emotion_trainer --dataset "path/to/your/dataset"
```

### Option 2: Use the Default Path

The trainer is set to use the path from your original script:
```
C:\Users\deole\Desktop\python\Faceproject.py\New folder\images\train
```

Simply run:
```powershell
python -m training.emotion_trainer
```

### Training Options

```powershell
# Basic training
python -m training.emotion_trainer

# With different backend
python -m training.emotion_trainer --backend mtcnn

# With different model
python -m training.emotion_trainer --model Facenet

# Skip plotting (faster)
python -m training.emotion_trainer --no-plot

# Skip saving results
python -m training.emotion_trainer --no-save

# Full command with all options
python -m training.emotion_trainer \
    --dataset "C:\path\to\your\dataset" \
    --backend retinaface \
    --model VGG-Face
```

### Expected Dataset Structure

```
your_dataset/
├── angry/
│   ├── image1.jpg
│   ├── image2.png
│   └── ...
├── happy/
│   ├── image1.jpg
│   └── ...
├── sad/
│   └── ...
├── fear/
│   └── ...
├── surprise/
│   └── ...
├── disgust/
│   └── ...
└── neutral/
    └── ...
```

## 🧪 Testing the System

### Run All Tests

```powershell
# Comprehensive test suite
python -m testing.test_moodify
```

### Run Specific Tests

```powershell
# Test only emotion detection
python -m unittest testing.test_moodify.TestEmotionDetection

# Test only song recommendations
python -m unittest testing.test_moodify.TestSongRecommendation

# Test only configuration
python -m unittest testing.test_moodify.TestConfiguration
```

## 🎵 Running the Main Application

### Enhanced Version (Recommended)

```powershell
# Run the enhanced application
python moodify_enhanced.py
```

### Original Version

```powershell
# Run the original application
python Moodify.py
```

## 🎛️ Configuration

### Main Configuration (`config/config.py`)

```python
# Weather API
WEATHER_API_KEY = 'your_api_key_here'

# Emotion Detection
DEEPFACE_BACKEND = 'retinaface'  # Options: opencv, retinaface, mtcnn, ssd, dlib
DEEPFACE_MODEL = 'VGG-Face'      # Options: VGV-Face, Facenet, OpenFace, DeepFace

# Camera Settings
CAMERA_INDEX = 0        # 0 for default camera
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# UI Theme
UI_THEME = {
    'bg_color': 'black',
    'fg_color': 'white',
    'button_bg': 'black',
    'button_fg': 'white'
}
```

### Song Database (`utils/song_database.py`)

The song database maps weather conditions and emotions to songs. You can customize it by:

1. Adding new songs to existing categories
2. Adding new weather conditions
3. Adding new emotions
4. Modifying the recommendation logic

## 🔧 Troubleshooting

### Common Issues

#### 1. Camera Not Working
```powershell
# Check available cameras
python -c "import cv2; print([i for i in range(10) if cv2.VideoCapture(i).isOpened()])"
```

#### 2. dlib Installation Issues
```powershell
# Install Visual Studio Build Tools first, then:
pip install cmake
pip install dlib
```

#### 3. DeepFace Model Download Issues
- First run might be slow (downloading models)
- Ensure internet connection
- Models are cached after first download

#### 4. Weather API Not Working
- Check your API key in `config/config.py`
- Verify internet connection
- Check API quota limits

### Performance Optimization

#### 1. Model Backend Selection
- **retinaface**: Most accurate, slower
- **opencv**: Fastest, less accurate
- **mtcnn**: Good balance
- **ssd**: Good speed/accuracy balance

#### 2. Camera Settings
```python
# In config/config.py, reduce resolution for better performance
FRAME_WIDTH = 320
FRAME_HEIGHT = 240
```

## 📈 Evaluation and Metrics

### Training Results

After training, you'll get:
- **Accuracy score**
- **Confusion matrix**
- **Per-class metrics** (precision, recall, F1-score)
- **Processing time statistics**
- **Visualizations** (plots and charts)

Results are saved in `training/results/` with timestamps.

### Understanding Results

- **Accuracy**: Overall correctness percentage
- **Precision**: How many selected items are relevant
- **Recall**: How many relevant items are selected
- **F1-Score**: Harmonic mean of precision and recall

### Improving Performance

1. **More Training Data**: Add more images per emotion
2. **Data Quality**: Use clear, well-lit images
3. **Balanced Dataset**: Equal number of images per emotion
4. **Different Backends**: Try different DeepFace backends
5. **Model Selection**: Experiment with different models

## 🎯 Usage Tips

### For Best Results:

1. **Good Lighting**: Ensure face is well-lit
2. **Clear View**: Face should be clearly visible
3. **Stable Camera**: Avoid shaky movements
4. **Internet Connection**: Required for weather API
5. **Valid City Names**: Use proper city names for weather

### Workflow:

1. **Start Video** → Begin camera feed
2. **Detect Emotion** → Analyze current frame
3. **Get Weather** → Fetch weather for your city
4. **Get Recommendation** → Receive song suggestion
5. **Play Song** → Opens YouTube search

## 🔄 Development Workflow

### For Development:

1. Make changes to code
2. Run tests: `python -m testing.test_moodify`
3. Test manually with the app
4. Commit changes

### For Training:

1. Prepare your dataset
2. Run training: `python -m training.emotion_trainer`
3. Evaluate results
4. Adjust parameters if needed
5. Repeat until satisfied

## 📚 Advanced Usage

### Custom Song Database

Edit `utils/song_database.py` to add your own songs:

```python
SONG_DATABASE = {
    'Clear': {
        'happy': ['Your Song 1', 'Your Song 2'],
        # ... more emotions
    },
    # ... more weather conditions
}
```

### Custom Models

You can experiment with different DeepFace models by changing the configuration:

```python
# In config/config.py
DEEPFACE_MODEL = 'Facenet'  # Try different models
DEEPFACE_BACKEND = 'mtcnn'  # Try different backends
```

### Batch Processing

For processing multiple images:

```python
from training.emotion_trainer import EmotionTrainer

trainer = EmotionTrainer(dataset_path="your/dataset/path")
results = trainer.train_and_evaluate()
trainer.plot_results(results)
```

## 🎉 You're All Set!

Your Moodify system is now ready to use! The enhanced version provides:

- ✅ Real-time emotion detection
- ✅ Weather integration
- ✅ Smart song recommendations
- ✅ Comprehensive testing
- ✅ Performance evaluation
- ✅ Easy configuration
- ✅ Beautiful UI

Enjoy your personalized music recommendations! 🎵