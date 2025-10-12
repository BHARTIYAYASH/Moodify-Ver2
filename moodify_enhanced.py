"""
Enhanced Moodify Application
A comprehensive emotion-based music recommendation system
"""

import tkinter as tk
from tkinter import ttk, messagebox
import cv2
import dlib
from deepface import DeepFace
import requests
import json
import webbrowser
from PIL import Image, ImageTk
import threading
import time
import os
import sys

# Add project root to path for imports
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_root)

from config.config import *
from utils.song_database import get_song_recommendation

class MoodifyApp:
    def __init__(self, root):
        self.root = root
        self.setup_ui()
        self.initialize_components()
        
    def setup_ui(self):
        """Setup the user interface"""
        self.root.title(WINDOW_TITLE)
        self.root.configure(bg=UI_THEME['bg_color'])
        self.root.geometry("800x700")
        
        # Create main frames
        self.create_control_frame()
        self.create_info_frame()
        self.create_video_frame()
        
    def create_control_frame(self):
        """Create control buttons frame"""
        control_frame = tk.Frame(self.root, bg=UI_THEME['bg_color'])
        control_frame.pack(pady=10, padx=10, fill=tk.X)
        
        # Video controls
        video_frame = tk.LabelFrame(control_frame, text="Video Controls", 
                                   bg=UI_THEME['bg_color'], fg=UI_THEME['fg_color'])
        video_frame.pack(side=tk.LEFT, padx=5, fill=tk.BOTH, expand=True)
        
        self.start_button = tk.Button(video_frame, text="Start Video", 
                                     command=self.start_video,
                                     bg=UI_THEME['button_bg'], fg=UI_THEME['button_fg'])
        self.start_button.pack(side=tk.LEFT, padx=5, pady=5)
        
        self.pause_button = tk.Button(video_frame, text="Pause Video", 
                                     command=self.pause_video,
                                     bg=UI_THEME['button_bg'], fg=UI_THEME['button_fg'])
        self.pause_button.pack(side=tk.LEFT, padx=5, pady=5)
        
        self.detect_button = tk.Button(video_frame, text="Detect Emotion", 
                                      command=self.capture_emotion,
                                      bg=UI_THEME['button_bg'], fg=UI_THEME['button_fg'])
        self.detect_button.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Weather controls
        weather_frame = tk.LabelFrame(control_frame, text="Weather", 
                                     bg=UI_THEME['bg_color'], fg=UI_THEME['fg_color'])
        weather_frame.pack(side=tk.RIGHT, padx=5, fill=tk.BOTH, expand=True)
        
        tk.Label(weather_frame, text="City:", bg=UI_THEME['bg_color'], 
                fg=UI_THEME['fg_color']).pack(side=tk.LEFT, padx=5)
        
        self.city_entry = tk.Entry(weather_frame, bg=UI_THEME['bg_color'], 
                                  fg=UI_THEME['fg_color'])
        self.city_entry.pack(side=tk.LEFT, padx=5, pady=5)
        self.city_entry.insert(0, "New York")  # Default city
        
        self.weather_button = tk.Button(weather_frame, text="Get Weather", 
                                       command=self.get_city_weather,
                                       bg=UI_THEME['button_bg'], fg=UI_THEME['button_fg'])
        self.weather_button.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Recommendation button
        self.recommend_button = tk.Button(control_frame, text="🎵 Get Song Recommendation", 
                                         command=self.recommend_and_play,
                                         bg='darkgreen', fg='white', font=('Arial', 12, 'bold'))
        self.recommend_button.pack(pady=10)
        
    def create_info_frame(self):
        """Create information display frame"""
        info_frame = tk.Frame(self.root, bg=UI_THEME['bg_color'])
        info_frame.pack(pady=10, padx=10, fill=tk.X)
        
        # Status labels
        self.emotion_label = tk.Label(info_frame, text="Emotion: Not detected", 
                                     bg=UI_THEME['bg_color'], fg='yellow', 
                                     font=('Arial', 12, 'bold'))
        self.emotion_label.pack(side=tk.LEFT, padx=20)
        
        self.weather_label = tk.Label(info_frame, text="Weather: Not fetched", 
                                     bg=UI_THEME['bg_color'], fg='cyan', 
                                     font=('Arial', 12, 'bold'))
        self.weather_label.pack(side=tk.LEFT, padx=20)
        
        self.song_label = tk.Label(info_frame, text="Song: No recommendation", 
                                  bg=UI_THEME['bg_color'], fg='lightgreen', 
                                  font=('Arial', 12, 'bold'))
        self.song_label.pack(side=tk.LEFT, padx=20)
        
    def create_video_frame(self):
        """Create video display frame"""
        video_container = tk.Frame(self.root, bg=UI_THEME['bg_color'])
        video_container.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        self.video_frame = tk.Label(video_container, bg='gray', 
                                   text="Video feed will appear here\nClick 'Start Video' to begin",
                                   fg='white', font=('Arial', 14))
        self.video_frame.pack(fill=tk.BOTH, expand=True)
        
    def initialize_components(self):
        """Initialize backend components"""
        self.cap = None
        self.detector = dlib.get_frontal_face_detector()
        self.video_running = False
        self.current_frame = None
        self.current_emotion = "Unknown"
        self.current_weather = "Unknown"
        
        # Initialize status
        self.update_status("Ready to start...")
        
    def update_status(self, message):
        """Update status in the title bar"""
        self.root.title(f"{WINDOW_TITLE} - {message}")
        
    def start_video(self):
        """Start video capture"""
        if not self.video_running:
            try:
                self.cap = cv2.VideoCapture(CAMERA_INDEX)
                if not self.cap.isOpened():
                    messagebox.showerror("Error", "Could not open camera. Please check if camera is connected.")
                    return
                
                self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
                self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
                
                self.video_running = True
                self.update_status("Video running...")
                self.start_button.configure(state='disabled')
                self.pause_button.configure(state='normal')
                self.update_frame()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to start video: {str(e)}")
                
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
                    
                    # Resize image to fit the frame
                    img = img.resize((640, 480), Image.Resampling.LANCZOS)
                    imgtk = ImageTk.PhotoImage(image=img)
                    
                    self.video_frame.imgtk = imgtk
                    self.video_frame.configure(image=imgtk, text="")
                    
            except Exception as e:
                print(f"Frame update error: {e}")
                
        if self.video_running:
            self.video_frame.after(VIDEO_UPDATE_INTERVAL, self.update_frame)
        else:
            if self.cap:
                self.cap.release()
                
    def pause_video(self):
        """Pause video capture"""
        self.video_running = False
        self.update_status("Video paused")
        self.start_button.configure(state='normal')
        self.pause_button.configure(state='disabled')
        
    def detect_emotion(self, frame):
        """Detect emotion from frame"""
        try:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.detector(gray)
            
            if len(faces) == 0:
                return "No face detected", frame
                
            for face in faces:
                x1, y1, x2, y2 = face.left(), face.top(), face.right(), face.bottom()
                face_region = frame[y1:y2, x1:x2]
                
                # Draw rectangle around face
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                
                # Analyze emotion
                result = DeepFace.analyze(img_path=face_region, 
                                        actions=['emotion'], 
                                        detector_backend=DEEPFACE_BACKEND,
                                        enforce_detection=False)
                
                if isinstance(result, list) and len(result) > 0:
                    emotion = result[0]['dominant_emotion']
                elif isinstance(result, dict):
                    emotion = result['dominant_emotion']
                else:
                    emotion = "Unknown"
                
                # Display emotion on frame
                cv2.putText(frame, emotion, (x1, y1 - 10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                
                return emotion, frame
                
        except Exception as e:
            print(f"Emotion detection error: {e}")
            return "Detection failed", frame
            
        return "No face detected", frame
        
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
                img = img.resize((640, 480), Image.Resampling.LANCZOS)
                imgtk = ImageTk.PhotoImage(image=img)
                
                self.video_frame.imgtk = imgtk
                self.video_frame.configure(image=imgtk)
                
                self.update_status("Emotion detected")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to detect emotion: {str(e)}")
                self.update_status("Emotion detection failed")
        else:
            messagebox.showwarning("Warning", "No video frame available. Please start video first.")
            
    def get_weather(self, city_name):
        """Fetch weather data from API"""
        try:
            complete_url = f"{WEATHER_BASE_URL}appid={WEATHER_API_KEY}&q={city_name}"
            response = requests.get(complete_url, timeout=10)
            data = response.json()
            
            if data["cod"] != "404":
                weather = data['weather'][0]['main']
                return weather
            else:
                return "City not found"
                
        except requests.exceptions.RequestException as e:
            print(f"Weather API error: {e}")
            return "API Error"
        except Exception as e:
            print(f"Weather processing error: {e}")
            return "Unknown"
            
    def get_city_weather(self):
        """Get weather for entered city"""
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Warning", "Please enter a city name.")
            return
            
        self.update_status("Fetching weather...")
        
        # Use threading to prevent UI freeze
        def fetch_weather():
            weather = self.get_weather(city)
            self.current_weather = weather
            self.root.after(0, lambda: self.weather_label.config(text=f"Weather: {weather}"))
            self.root.after(0, lambda: self.update_status("Weather updated"))
            
        threading.Thread(target=fetch_weather, daemon=True).start()
        
    def recommend_and_play(self):
        """Recommend song and open in browser"""
        if self.current_emotion == "Unknown" or "not detected" in self.current_emotion.lower():
            messagebox.showwarning("Warning", "Please detect emotion first.")
            return
            
        if self.current_weather == "Unknown" or "not fetched" in self.current_weather.lower():
            messagebox.showwarning("Warning", "Please fetch weather data first.")
            return
            
        try:
            song = get_song_recommendation(self.current_weather, self.current_emotion)
            self.song_label.config(text=f"Song: {song}")
            
            if song != "No song found":
                # Open YouTube search
                search_url = f"https://www.youtube.com/results?search_query={song.replace(' ', '+')}"
                webbrowser.open(search_url)
                self.update_status(f"Playing: {song}")
            else:
                messagebox.showinfo("Info", "No song recommendation available for this combination.")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to get recommendation: {str(e)}")
            
    def on_closing(self):
        """Handle application closing"""
        if self.video_running:
            self.pause_video()
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        self.root.quit()

def main():
    """Main application entry point"""
    try:
        root = tk.Tk()
        app = MoodifyApp(root)
        
        # Handle window closing
        root.protocol("WM_DELETE_WINDOW", app.on_closing)
        
        # Start the GUI
        root.mainloop()
        
    except Exception as e:
        print(f"Application error: {e}")
        messagebox.showerror("Critical Error", f"Application failed to start: {str(e)}")

if __name__ == "__main__":
    main()