import tkinter as tk
from tkinter import ttk, font
import cv2
from deepface import DeepFace
import requests
import webbrowser
from PIL import Image, ImageTk
import numpy as np
import os
from datetime import datetime


class ModernMoodifyApp:
    def __init__(self, root):
        self.root = root
        self.setup_ui()
        self.initialize_components()
        
    def setup_ui(self):
        """Setup modern UI with enhanced styling"""
        # Configure main window
        self.root.title("Moodify - Emotion & Weather Based Music")
        self.root.geometry("1000x700")
        self.root.minsize(900, 600)
        
        # Modern color scheme (black, white, grey, brown tones)
        self.colors = {
            'bg_primary': '#0d0d0d',
            'bg_secondary': '#1a1a1a',
            'bg_tertiary': '#262626',
            'accent_primary': '#8b5a2b',
            'accent_secondary': '#d4af37',
            'text_primary': '#f0f0f0',
            'text_secondary': '#b0b0b0',
            'success': '#4caf50',
            'warning': '#ff9800',
            'error': '#f44336'
        }
        
        # Configure styles
        self.root.configure(bg=self.colors['bg_primary'])
        
        # Create custom fonts
        self.title_font = font.Font(family="Helvetica", size=16, weight="bold")
        self.header_font = font.Font(family="Helvetica", size=12, weight="bold")
        self.body_font = font.Font(family="Helvetica", size=10)
        self.small_font = font.Font(family="Helvetica", size=9)
        
        # Create main layout
        self.create_header()
        self.create_main_content()
        self.create_status_bar()
        
    def create_header(self):
        """Create modern header with app title and description"""
        header_frame = tk.Frame(self.root, bg=self.colors['bg_secondary'], height=80)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # App title
        title_label = tk.Label(
            header_frame, 
            text="MOODIFY", 
            font=self.title_font,
            fg=self.colors['accent_secondary'],
            bg=self.colors['bg_secondary']
        )
        title_label.pack(pady=(20, 5))
        
        # App subtitle
        subtitle_label = tk.Label(
            header_frame, 
            text="Emotion & Weather Based Music Recommendation", 
            font=self.small_font,
            fg=self.colors['text_secondary'],
            bg=self.colors['bg_secondary']
        )
        subtitle_label.pack()
        
    def create_main_content(self):
        """Create main content area with improved layout"""
        # Main container
        main_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left panel - Video and controls
        left_frame = tk.Frame(main_frame, bg=self.colors['bg_secondary'], relief=tk.FLAT, bd=0)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Video display area
        self.create_video_section(left_frame)
        
        # Right panel - Information and controls
        right_frame = tk.Frame(main_frame, bg=self.colors['bg_secondary'], relief=tk.FLAT, bd=0)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Information sections
        self.create_info_sections(right_frame)
        
    def create_video_section(self, parent):
        """Create video display section with modern styling"""
        # Section header
        video_header = tk.Frame(parent, bg=self.colors['bg_tertiary'], height=40)
        video_header.pack(fill=tk.X, padx=0, pady=(0, 10))
        video_header.pack_propagate(False)
        
        video_label = tk.Label(
            video_header,
            text="🎥 LIVE VIDEO FEED",
            font=self.header_font,
            fg=self.colors['accent_primary'],
            bg=self.colors['bg_tertiary']
        )
        video_label.pack(pady=10)
        
        # Video frame
        video_container = tk.Frame(parent, bg=self.colors['bg_primary'], relief=tk.RAISED, bd=1)
        video_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 20))
        
        self.video_frame = tk.Label(
            video_container,
            bg='#000000',
            text="Camera feed will appear here\nClick 'Start Camera' to begin",
            fg=self.colors['text_secondary'],
            font=self.small_font
        )
        self.video_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Control buttons
        control_frame = tk.Frame(parent, bg=self.colors['bg_secondary'])
        control_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # Style for buttons
        button_style = {
            'font': self.body_font,
            'relief': tk.FLAT,
            'bd': 0,
            'padx': 15,
            'pady': 8
        }
        
        self.start_button = tk.Button(
            control_frame,
            text="▶ Start Camera",
            bg=self.colors['accent_primary'],
            fg=self.colors['text_primary'],
            activebackground='#6b4a1b',
            activeforeground=self.colors['text_primary'],
            **button_style,
            command=self.start_video
        )
        self.start_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.pause_button = tk.Button(
            control_frame,
            text="⏸ Pause",
            bg=self.colors['bg_tertiary'],
            fg=self.colors['text_primary'],
            activebackground='#363636',
            activeforeground=self.colors['text_primary'],
            state=tk.DISABLED,
            **button_style,
            command=self.pause_video
        )
        self.pause_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.detect_button = tk.Button(
            control_frame,
            text="🔍 Detect Emotion",
            bg=self.colors['accent_secondary'],
            fg=self.colors['bg_primary'],
            activebackground='#b48f17',
            activeforeground=self.colors['bg_primary'],
            **button_style,
            command=self.capture_emotion
        )
        self.detect_button.pack(side=tk.LEFT)
        
    def create_info_sections(self, parent):
        """Create information sections with modern cards"""
        # Emotion card
        emotion_frame = self.create_info_card(parent, "😊 CURRENT EMOTION", 150)
        self.emotion_label = tk.Label(
            emotion_frame,
            text="Emotion: Not detected",
            font=self.header_font,
            fg=self.colors['accent_secondary'],
            bg=self.colors['bg_secondary']
        )
        self.emotion_label.pack(pady=20)
        
        # Weather card
        weather_frame = self.create_info_card(parent, "🌤️ WEATHER INFORMATION", 150)
        weather_inner = tk.Frame(weather_frame, bg=self.colors['bg_secondary'])
        weather_inner.pack(fill=tk.X, padx=15, pady=10)
        
        # City input
        city_frame = tk.Frame(weather_inner, bg=self.colors['bg_secondary'])
        city_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(
            city_frame,
            text="City:",
            font=self.body_font,
            fg=self.colors['text_primary'],
            bg=self.colors['bg_secondary']
        ).pack(side=tk.LEFT)
        
        self.city_entry = tk.Entry(
            city_frame,
            font=self.body_font,
            bg=self.colors['bg_tertiary'],
            fg=self.colors['text_primary'],
            relief=tk.FLAT,
            insertbackground=self.colors['text_primary']
        )
        self.city_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 10))
        self.city_entry.insert(0, "New York")
        
        self.weather_button = tk.Button(
            city_frame,
            text="Get Weather",
            font=self.small_font,
            bg=self.colors['accent_primary'],
            fg=self.colors['text_primary'],
            activebackground='#6b4a1b',
            activeforeground=self.colors['text_primary'],
            relief=tk.FLAT,
            padx=10,
            command=self.get_city_weather
        )
        self.weather_button.pack(side=tk.RIGHT)
        
        # Weather display
        self.weather_label = tk.Label(
            weather_inner,
            text="Weather: Not fetched",
            font=self.body_font,
            fg=self.colors['text_secondary'],
            bg=self.colors['bg_secondary']
        )
        self.weather_label.pack(anchor=tk.W)
        
        # Song recommendation card
        song_frame = self.create_info_card(parent, "🎵 RECOMMENDED SONG", 200)
        self.song_label = tk.Label(
            song_frame,
            text="Song: No recommendation",
            font=self.header_font,
            fg=self.colors['success'],
            bg=self.colors['bg_secondary'],
            wraplength=300,
            justify=tk.CENTER
        )
        self.song_label.pack(pady=20)
        
        self.recommend_button = tk.Button(
            song_frame,
            text="▶ Play on YouTube",
            font=self.body_font,
            bg=self.colors['success'],
            fg=self.colors['text_primary'],
            activebackground='#3d8b40',
            activeforeground=self.colors['text_primary'],
            relief=tk.FLAT,
            padx=20,
            pady=10,
            command=self.recommend_and_play
        )
        self.recommend_button.pack(pady=(0, 20))
        
    def create_info_card(self, parent, title, height):
        """Create a modern card-style information container"""
        card_frame = tk.Frame(parent, bg=self.colors['bg_secondary'], relief=tk.FLAT, bd=0)
        card_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Card header
        header_frame = tk.Frame(card_frame, bg=self.colors['bg_tertiary'], height=35)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(
            header_frame,
            text=title,
            font=self.header_font,
            fg=self.colors['accent_primary'],
            bg=self.colors['bg_tertiary']
        ).pack(pady=10)
        
        # Card content area
        content_frame = tk.Frame(card_frame, bg=self.colors['bg_secondary'], height=height-35)
        content_frame.pack(fill=tk.BOTH, expand=True)
        content_frame.pack_propagate(False)
        
        return content_frame
        
    def create_status_bar(self):
        """Create status bar at the bottom"""
        self.status_frame = tk.Frame(self.root, bg=self.colors['bg_tertiary'], height=30)
        self.status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        self.status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(
            self.status_frame,
            text="Ready to start...",
            font=self.small_font,
            fg=self.colors['text_secondary'],
            bg=self.colors['bg_tertiary']
        )
        self.status_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Time display
        self.time_label = tk.Label(
            self.status_frame,
            text=datetime.now().strftime("%H:%M"),
            font=self.small_font,
            fg=self.colors['text_secondary'],
            bg=self.colors['bg_tertiary']
        )
        self.time_label.pack(side=tk.RIGHT, padx=10, pady=5)
        
        # Update time every minute
        self.update_time()
        
    def update_time(self):
        """Update the time display"""
        self.time_label.config(text=datetime.now().strftime("%H:%M"))
        self.root.after(60000, self.update_time)  # Update every minute
        
    def initialize_components(self):
        """Initialize backend components"""
        self.cap = None
        self.video_running = False
        self.current_frame = None
        self.current_emotion = "Unknown"
        self.current_weather = "Unknown"
        self.video_frame_image_ref = None
        
        # Initialize status
        self.update_status("Ready to start...")
        
    def update_status(self, message):
        """Update status bar message"""
        self.status_label.config(text=message)
        # Add a temporary status that clears after 3 seconds
        self.root.after(3000, lambda: self.status_label.config(text="Ready"))
        
    def start_video(self):
        """Start video capture"""
        if not self.video_running:
            try:
                self.cap = cv2.VideoCapture(0)
                if not self.cap.isOpened():
                    self.update_status("Error: Could not open camera")
                    return
                
                self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                
                self.video_running = True
                self.update_status("Camera started")
                self.start_button.config(state=tk.DISABLED, bg=self.colors['bg_tertiary'])
                self.pause_button.config(state=tk.NORMAL, bg=self.colors['accent_primary'])
                self.update_frame()
                
            except Exception as e:
                self.update_status(f"Camera error: {str(e)}")
                
    def update_frame(self):
        """Update video frame continuously"""
        if self.video_running and self.cap and self.cap.isOpened():
            try:
                ret, frame = self.cap.read()
                if ret:
                    self.current_frame = frame.copy()
                    
                    # Convert frame for display
                    cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    img = Image.fromarray(cv2image)
                    
                    # Resize to fit the display area while maintaining aspect ratio
                    img.thumbnail((400, 300), Image.Resampling.LANCZOS)
                    imgtk = ImageTk.PhotoImage(image=img)
                    
                    self.video_frame.config(image=imgtk, text="")
                    self.video_frame_image_ref = imgtk
                    
            except Exception as e:
                self.update_status(f"Frame error: {str(e)}")
                
        if self.video_running:
            self.video_frame.after(30, self.update_frame)
        else:
            if self.cap:
                self.cap.release()
                
    def pause_video(self):
        """Pause video capture"""
        self.video_running = False
        self.update_status("Camera paused")
        self.start_button.config(state=tk.NORMAL, bg=self.colors['accent_primary'])
        self.pause_button.config(state=tk.DISABLED, bg=self.colors['bg_tertiary'])
        
    def detect_emotion(self, frame):
        """Detect emotion from frame"""
        try:
            # Convert to grayscale for face detection
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Use Haar Cascade for face detection
            cv2_path = cv2.__path__[0]
            haarcascade_path = os.path.join(cv2_path, 'data', 'haarcascade_frontalface_default.xml')
            if not os.path.exists(haarcascade_path):
                haarcascade_path = 'haarcascade_frontalface_default.xml'
                
            face_cascade = cv2.CascadeClassifier(haarcascade_path)
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            
            if len(faces) == 0:
                return "No face detected", frame
                
            emotion = "Unknown"
            for (x, y, w, h) in faces:
                # Draw rectangle around face
                cv2.rectangle(frame, (x, y), (x+w, y+h), (139, 90, 43), 2)  # Brown color
                
                # Extract face region
                face_region = frame[y:y+h, x:x+w]
                
                if face_region.size == 0:
                    continue
                    
                # Save face region to temporary file for DeepFace
                temp_filename = "temp_face.jpg"
                cv2.imwrite(temp_filename, face_region)
                
                # Analyze emotion using DeepFace
                obj = DeepFace.analyze(img_path=temp_filename, actions=['emotion'], enforce_detection=False)
                
                # Handle results
                if isinstance(obj, list) and len(obj) > 0:
                    if isinstance(obj[0], dict):
                        emotion = obj[0].get('dominant_emotion', 'Unknown')
                elif isinstance(obj, dict):
                    emotion = obj.get('dominant_emotion', 'Unknown')
                
                # Display emotion on frame
                cv2.putText(frame, emotion, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (212, 175, 55), 2)
                
                # Clean up temporary file
                if os.path.exists(temp_filename):
                    os.remove(temp_filename)
                
                # Process only the first detected face
                break
                
            return emotion, frame
            
        except Exception as e:
            print(f"Emotion detection error: {e}")
            # Clean up temporary file if it exists
            if 'temp_filename' in locals() and os.path.exists("temp_face.jpg"):
                os.remove("temp_face.jpg")
            return "Detection failed", frame
            
    def capture_emotion(self):
        """Capture and analyze current frame for emotion"""
        if self.current_frame is not None:
            try:
                self.update_status("Detecting emotion...")
                emotion, processed_frame = self.detect_emotion(self.current_frame.copy())
                
                self.current_emotion = emotion
                self.emotion_label.config(text=f"Emotion: {emotion}")
                
                # Display processed frame
                cv2image = cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(cv2image)
                img.thumbnail((400, 300), Image.Resampling.LANCZOS)
                imgtk = ImageTk.PhotoImage(image=img)
                
                self.video_frame.config(image=imgtk)
                self.video_frame_image_ref = imgtk
                
                self.update_status(f"Emotion detected: {emotion}")
                
            except Exception as e:
                self.update_status(f"Detection error: {str(e)}")
        else:
            self.update_status("No video frame available. Start camera first.")
            
    def get_weather(self, city_name):
        """Fetch weather data from API"""
        try:
            api_key = '0e4b84ad3970947c687b626d4b323f42'
            base_url = "http://api.openweathermap.org/data/2.5/weather?"
            complete_url = base_url + "appid=" + api_key + "&q=" + city_name
            response = requests.get(complete_url, timeout=10)
            data = response.json()
            
            if data["cod"] != "404":
                weather = data['weather'][0]['main']
                return weather
            else:
                return "City not found"
                
        except requests.exceptions.RequestException:
            return "Network error"
        except Exception:
            return "Unknown"
            
    def get_city_weather(self):
        """Get weather for entered city"""
        city = self.city_entry.get().strip()
        if not city:
            self.update_status("Please enter a city name")
            return
            
        self.update_status("Fetching weather...")
        
        weather = self.get_weather(city)
        self.current_weather = weather
        self.weather_label.config(text=f"Weather: {weather}")
        self.update_status(f"Weather updated: {weather}")
        
    def get_song_recommendation(self, weather, emotion):
        """Get song recommendation based on weather and emotion"""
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
            song = songsdict[weather][emotion][0]
            return song
        else:
            return "No song found"
            
    def recommend_and_play(self):
        """Recommend song and open in browser"""
        if self.current_emotion == "Unknown" or "not detected" in self.current_emotion.lower():
            self.update_status("Please detect emotion first")
            return
            
        if self.current_weather == "Unknown" or "not fetched" in self.current_weather.lower():
            self.update_status("Please fetch weather data first")
            return
            
        try:
            song = self.get_song_recommendation(self.current_weather, self.current_emotion)
            self.song_label.config(text=f"Song: {song}")
            
            if song != "No song found":
                # Open YouTube search
                search_url = f"https://www.youtube.com/results?search_query={song.replace(' ', '+')}"
                webbrowser.open(search_url)
                self.update_status(f"Playing: {song}")
            else:
                self.update_status("No recommendation available")
                
        except Exception as e:
            self.update_status(f"Recommendation error: {str(e)}")
            
    def on_closing(self):
        """Handle application closing"""
        if self.video_running:
            self.pause_video()
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        self.root.destroy()


def main():
    """Main application entry point"""
    try:
        root = tk.Tk()
        app = ModernMoodifyApp(root)
        
        # Handle window closing
        root.protocol("WM_DELETE_WINDOW", app.on_closing)
        
        # Start the GUI
        root.mainloop()
        
    except Exception as e:
        print(f"Application error: {e}")


if __name__ == "__main__":
    main()