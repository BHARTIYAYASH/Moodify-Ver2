# Configuration file for Moodify application

# Weather API Configuration
WEATHER_API_KEY = 'c60ea33c14a989697419a93d78ecabef'  # Replace with your OpenWeatherMap API key
WEATHER_BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

# Emotion Detection Configuration
EMOTION_CLASSES = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
DEEPFACE_BACKEND = 'retinaface'  # Options: opencv, retinaface, mtcnn, ssd, dlib
DEEPFACE_MODEL = 'VGG-Face'  # Options: VGG-Face, Facenet, OpenFace, DeepFace

# UI Configuration
WINDOW_TITLE = "Moodify: Personalized Music Recommendation System"
VIDEO_UPDATE_INTERVAL = 10  # milliseconds
UI_THEME = {
    'bg_color': 'black',
    'fg_color': 'white',
    'button_bg': 'black',
    'button_fg': 'white'
}

# Camera Configuration
CAMERA_INDEX = 0  # Default camera (0 for built-in webcam)
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Model Paths
MODEL_DIR = 'training/models/'
DATASET_DIR = 'training/dataset/'