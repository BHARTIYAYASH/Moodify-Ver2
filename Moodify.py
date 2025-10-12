import tkinter as tk
import cv2
from deepface import DeepFace
import requests
import json
import webbrowser
from PIL import Image, ImageTk
import numpy as np
import os


# Backend functions (from your provided code)
def detect_emotion(frame):
    try:
        # Ensure frame is in the correct format for emotion detection
        # Convert frame to BGR if needed
        if len(frame.shape) == 3:
            if frame.shape[2] == 4:  # RGBA format
                frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGBA2BGR)
            elif frame.shape[2] == 3:  # Already BGR
                frame_bgr = frame
            else:
                frame_bgr = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)
        else:
            # Grayscale image
            frame_bgr = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)
        
        # For face detection, we'll use a simpler approach
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
        
        # Use a simple face detection approach
        # Try to load the cascade classifier with a more compatible approach
        try:
            # Try to get the path to the haarcascade file
            cv2_path = cv2.__path__[0]
            haarcascade_path = os.path.join(cv2_path, 'data', 'haarcascade_frontalface_default.xml')
        except (AttributeError, IndexError):
            # Fallback if we can't determine the path
            haarcascade_path = 'haarcascade_frontalface_default.xml'
            
        face_cascade = cv2.CascadeClassifier(haarcascade_path)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        emotion = "Unknown"  # Initialize emotion to "Unknown"
        
        for (x, y, w, h) in faces:
            # Draw rectangle around face
            cv2.rectangle(frame_bgr, (x, y), (x+w, y+h), (0, 255, 0), 3)
            
            # Extract face region
            face_region = frame_bgr[y:y+h, x:x+w]
            
            # Check if face region is valid
            if face_region.size == 0:
                continue
                
            # Save face region to temporary file for DeepFace (more reliable)
            temp_filename = "temp_face.jpg"
            cv2.imwrite(temp_filename, face_region)
            
            # Analyze emotion using DeepFace
            obj = DeepFace.analyze(img_path=temp_filename, actions=['emotion'], enforce_detection=False)
            
            # Handle both list and dict results from DeepFace
            if isinstance(obj, list) and len(obj) > 0:
                if isinstance(obj[0], dict):
                    emotion = obj[0].get('dominant_emotion', 'Unknown') if 'dominant_emotion' in obj[0] else 'Unknown'
                else:
                    emotion = 'Unknown'
            elif isinstance(obj, dict):
                emotion = obj.get('dominant_emotion', 'Unknown') if 'dominant_emotion' in obj else 'Unknown'
                
            cv2.putText(frame_bgr, emotion, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Clean up temporary file
            if os.path.exists(temp_filename):
                os.remove(temp_filename)
        
        # Convert back to RGBA for display
        frame_rgba = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGBA)
        return emotion, frame_rgba  # Return emotion and modified frame
    except Exception as e:
        print(f"Error in detect_emotion: {e}")
        # Clean up temporary file if it exists
        temp_filename = "temp_face.jpg"
        if os.path.exists(temp_filename):
            os.remove(temp_filename)
        return "Error", frame


def get_weather(city_name):
    api_key = '0e4b84ad3970947c687b626d4b323f42'  # Replace with your API key
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = base_url + "appid=" + api_key + "&q=" + city_name
    response = requests.get(complete_url)
    x = response.json()
    if x["cod"] != "404":
        weather = x['weather'][0]['main']
        return weather
    else:
        return "Unknown"

def get_song_recommendation(weather, emotion):
    songsdict = { 
        'Clear': {
        'angry': ["Ziddi Dil"],
        'disgust': ["Channa Mereya"],
        'fear': ["Kabira"],
        'happy': ["Yeh Ishq Hai"],
        'sad': ["Khairiyat"],
        'surprise': ["Dilli Wali Girlfriend"],
        'neutral': ["Ilahi"]
    },
    'Clouds': {
        'angry': ["Break Stuff"],
        'disgust': ["Agar Tum Saath Ho"],
        'fear': ["Kabira"],
        'happy': ["clouds happy song"],
        'sad': ["Channa Mereya"],
        'surprise': ["Phir Le Aaya Dil"],
        'neutral': ["clouds neutral song"]
    },
    'Rain': {
        'angry': ["Kabhi Jo Baadal Barse"],
        'disgust': ["Aaj Phir Tum Pe"],
        'fear': ["Ae Dil Hai Mushkil"],
        'happy': ["Pyar Hua Ikrar Hua"],
        'sad': ["Tum Hi Ho"],
        'surprise': ["Barso Re Megha"],
        'neutral': ["Jaane Tu... Ya Jaane Na"]
    },
    'Drizzle': {
        'angry': ["Shoutout At Lokhandwala"],
        'disgust': ["Mehngai Dayain"],
        'fear': ["Rabtaa"],
        'happy': ["Aaj Kal Tere Mere"],
        'sad': ["Rimjhim Gire Sawan"],
        'surprise': ["Chaiyya Chaiyya"],
        'neutral': ["Tum Ho"]
    },
    'Thunderstorm': {
        'angry': ["Zinda"],
        'disgust': ["Zehnaseeb"],
        'fear': ["Nadaan Parindey"],
        'happy': ["Galliyan"],
        'sad': ["Tum Hi Ho"],
        'surprise': ["Aaj Ki Raat"],
        'neutral': ["kyun"]
    },
    'Snow': {
        'angry': ["Teri Deewani"],
        'disgust': ["Kaise Mujhe"],
        'fear': ["Tere Bin"],
        'happy': ["Yeh Haseen Wadiya"],
        'sad': ["Tum Bin Jiy Jaye Kaise"],
        'surprise': ["Tum Jo Mil Gaye Ho"],
        'neutral': ["Ae Zindagi Gale Laga Le"]
    },
    'Mist': {
        'angry': ["Bekhayali"],
        'disgust': ["Kabira"],
        'fear': ["Mann Mera"],
        'happy': ["Tum Jo Aaye"],
        'sad': ["Tadap Tadap"],
        'surprise': ["Tera Ban Jaunga"],
        'neutral': ["Tum Mile"]
    },
    'Fog': {
        'angry': ["Sadda Haq"],
        'disgust': ["Phir Bhi Tumko Chahunga"],
        'fear': ["Zehenaseeb"],
        'happy': ["Aaj Kal Zindagi"],
        'sad': ["Jiya Re"],
        'surprise': ["Tum Jo Mil Gaye Ho"],
        'neutral': ["Kahi Toh Hogi Vo"]
    },
    'Smoke': {
        'angry': ["Jo Bhi Mai"],
        'disgust': ["Kyun"],
        'fear': ["Phir Le Aaya Dil"],
        'happy': ["Jee Le Zara"],
        'sad': ["Bekhayali"],
        'surprise': ["BIntehan"],
        'neutral': ["Tum Hi Ho"]
    }
    }
    if weather in songsdict and emotion in songsdict[weather]:
        song = songsdict[weather][emotion][0]  # Get first song from list
        return song
    else:
        return "No song found"

# Global variables
cap = None
emotion_label = None
weather_label = None
song_label = None
video_running = False
current_frame = None  # Store the latest frame
video_frame_image_ref = None  # Global reference to prevent garbage collection


def start_video():
    global video_running, cap
    if not video_running:
        video_running = True
        cap = cv2.VideoCapture(0)  # Initialize video capture
        if not cap.isOpened():
            print("Error: Could not open video capture")
            video_running = False
            return
        update_frame()


# Update video frame continuously
def update_frame():
    global current_frame, cap, video_running, video_frame, video_frame_image_ref
    if video_running and cap and cap.isOpened():
        ret, frame = cap.read()
        if ret:
            current_frame = frame.copy()
            cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA)
            img = Image.fromarray(cv2image)
            imgtk = ImageTk.PhotoImage(image=img)
            video_frame.configure(image=imgtk)
            # Store reference to avoid garbage collection
            video_frame_image_ref = imgtk
    if video_running:
        video_frame.after(10, update_frame)
    else:
        if cap:
            cap.release()
        cv2.destroyAllWindows()

def pause_video():
    global video_running
    video_running = False

def capture_emotion():
    global emotion_label, current_frame, video_frame, video_frame_image_ref
    if current_frame is not None:
        emotion, frame = detect_emotion(current_frame.copy())
        if emotion_label:
            emotion_label.config(text="Emotion: " + emotion)
        cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA) if len(frame.shape) == 3 and frame.shape[2] == 3 else frame
        img = Image.fromarray(cv2image)
        imgtk = ImageTk.PhotoImage(image=img)
        if video_frame:
            video_frame.configure(image=imgtk)
            # Store reference to avoid garbage collection
            video_frame_image_ref = imgtk
    else:
        if emotion_label:
            emotion_label.config(text="Emotion: Unknown")


def get_city_weather():
    global weather_label
    if weather_label:
        city = city_entry.get()
        weather = get_weather(city)
        weather_label.config(text="Weather: " + weather)

def recommend_and_play():
    global song_label
    if weather_label and emotion_label and song_label:
        weather = weather_label.cget("text").split(": ")[1]
        emotion = emotion_label.cget("text").split(": ")[1]
        song = get_song_recommendation(weather, emotion)
        song_label.config(text="Song: " + song)
        # Search and play song on YouTube (replace with your preferred method)
        webbrowser.open("https://www.youtube.com/results?search_query=" + song)

# Create main window and UI elements
# Create the main window and configure the style

# Create main window and UI elements
root = tk.Tk()
root.title("Moodify: Personalized Songs using Emotion and Weather Data")
root.configure(bg="black")  # Set the background color to black

# Create a Frame to hold all the buttons and entry fields
top_frame = tk.Frame(root, bg="black")
top_frame.pack(pady=10)  # Add some padding around the frame

# Create a Frame to hold the video control buttons
button_frame = tk.Frame(top_frame, bg="black")
button_frame.pack(side=tk.LEFT, padx=5)  # Pack the button frame on the left

start_button = tk.Button(button_frame, text="Start Video", command=start_video, bg="black", fg="white")
start_button.pack(side=tk.LEFT, padx=5)


pause_button = tk.Button(button_frame, text="Pause Video", command=pause_video, bg="black", fg="white")
pause_button.pack(side=tk.LEFT, padx=5)

detect_emotion_button = tk.Button(button_frame, text="Detect Emotion", command=capture_emotion, bg="black", fg="white")
detect_emotion_button.pack(side=tk.LEFT, padx=5)

# Create a Frame to hold the city entry and weather button
city_frame = tk.Frame(top_frame, bg="black")
city_frame.pack(side=tk.LEFT, padx=10)  # Pack the city frame on the left with some padding

city_label = tk.Label(city_frame, text="Enter City:", bg="black", fg="white")
city_label.pack(side=tk.LEFT, padx=5)

city_entry = tk.Entry(city_frame, bg="black", fg="white")
city_entry.pack(side=tk.LEFT, padx=5)

weather_button = tk.Button(city_frame, text="Get Weather", command=get_city_weather, bg="black", fg="white")
weather_button.pack(side=tk.LEFT, padx=5)

recommend_button = tk.Button(top_frame, text="Recommend Song", command=recommend_and_play, bg="black", fg="white")
recommend_button.pack(side=tk.LEFT, padx=10)  # Pack the recommend button on the left with some padding

weather_label = tk.Label(root, text="Weather: ", bg="black", fg="white")
weather_label.pack(pady=20, padx=20)

song_label = tk.Label(root, text="Song: ", bg="black", fg="white")
song_label.pack(pady=20, padx=20)

video_frame = tk.Label(root, bg="black")
video_frame.pack()

emotion_label = tk.Label(root, text="Emotion: ", bg="black", fg="white")
emotion_label.pack()

# Initialize the video capture
cap = cv2.VideoCapture(0)
if cap.isOpened():
    cap.release()  # Release it immediately to avoid conflicts

root.mainloop()