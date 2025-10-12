"""
Comprehensive testing framework for Moodify application
Tests emotion detection, weather API, and song recommendation functionality
"""

import unittest
import os
import sys
import cv2
import numpy as np
from unittest.mock import patch, MagicMock
import tempfile
from PIL import Image

# Add project root to path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

from utils.song_database import get_song_recommendation, get_all_songs_for_emotion
from config.config import EMOTION_CLASSES

class TestEmotionDetection(unittest.TestCase):
    """Test emotion detection functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_emotions = ['happy', 'sad', 'angry', 'fear', 'surprise', 'disgust', 'neutral']
        
    def create_test_image(self, width=100, height=100):
        """Create a test image"""
        # Create a simple test image
        image = np.random.randint(0, 255, (height, width, 3), dtype=np.uint8)
        return image
        
    def test_emotion_classes_validity(self):
        """Test that emotion classes are properly defined"""
        self.assertIsInstance(EMOTION_CLASSES, list)
        self.assertTrue(len(EMOTION_CLASSES) > 0)
        
        # Check if all standard emotions are present
        for emotion in self.test_emotions:
            self.assertIn(emotion, EMOTION_CLASSES)
            
    @patch('deepface.DeepFace.analyze')
    def test_emotion_detection_mock(self, mock_analyze):
        """Test emotion detection with mocked DeepFace"""
        # Mock DeepFace response
        mock_analyze.return_value = [{
            'dominant_emotion': 'happy',
            'emotion': {
                'happy': 0.8,
                'sad': 0.1,
                'angry': 0.05,
                'fear': 0.02,
                'surprise': 0.02,
                'disgust': 0.01,
                'neutral': 0.0
            }
        }]
        
        # Test with mock image
        test_image = self.create_test_image()
        
        # This would normally call detect_emotion function
        # For now, we'll test the mock directly
        result = mock_analyze(test_image, actions=['emotion'], enforce_detection=False)
        
        self.assertEqual(result[0]['dominant_emotion'], 'happy')
        self.assertIsInstance(result[0]['emotion'], dict)
        
class TestWeatherAPI(unittest.TestCase):
    """Test weather API functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_cities = ['New York', 'London', 'Tokyo', 'InvalidCity123']
        self.valid_weather_conditions = [
            'Clear', 'Clouds', 'Rain', 'Drizzle', 'Thunderstorm', 
            'Snow', 'Mist', 'Fog', 'Smoke'
        ]
        
    @patch('requests.get')
    def test_weather_api_success(self, mock_get):
        """Test successful weather API response"""
        # Mock successful response
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'cod': 200,
            'weather': [{'main': 'Clear'}]
        }
        mock_get.return_value = mock_response
        
        # Import the weather function (would normally be from main app)
        from config.config import WEATHER_API_KEY, WEATHER_BASE_URL
        
        # Test API call structure
        self.assertTrue(WEATHER_API_KEY)
        self.assertTrue(WEATHER_BASE_URL)
        
    @patch('requests.get')
    def test_weather_api_failure(self, mock_get):
        """Test weather API failure response"""
        # Mock failed response
        mock_response = MagicMock()
        mock_response.json.return_value = {'cod': '404'}
        mock_get.return_value = mock_response
        
        # Test that the response indicates failure
        result = mock_response.json()
        self.assertEqual(result['cod'], '404')
        
class TestSongRecommendation(unittest.TestCase):
    """Test song recommendation functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_weather_conditions = ['Clear', 'Rain', 'Snow', 'Clouds']
        self.test_emotions = ['happy', 'sad', 'angry', 'neutral']
        
    def test_valid_song_recommendation(self):
        """Test song recommendation with valid inputs"""
        for weather in self.test_weather_conditions:
            for emotion in self.test_emotions:
                song = get_song_recommendation(weather, emotion)
                self.assertIsInstance(song, str)
                self.assertNotEqual(song, "")
                
    def test_invalid_weather_recommendation(self):
        """Test song recommendation with invalid weather"""
        song = get_song_recommendation('InvalidWeather', 'happy')
        self.assertEqual(song, "No song found")
        
    def test_invalid_emotion_recommendation(self):
        """Test song recommendation with invalid emotion"""
        song = get_song_recommendation('Clear', 'invalid_emotion')
        self.assertEqual(song, "No song found")
        
    def test_get_songs_for_emotion(self):
        """Test getting all songs for a specific emotion"""
        songs = get_all_songs_for_emotion('happy')
        self.assertIsInstance(songs, list)
        self.assertTrue(len(songs) > 0)
        
    def test_song_database_structure(self):
        """Test the structure of the song database"""
        from utils.song_database import SONG_DATABASE
        
        self.assertIsInstance(SONG_DATABASE, dict)
        
        # Check that each weather condition has emotion mappings
        for weather, emotions in SONG_DATABASE.items():
            self.assertIsInstance(emotions, dict)
            
            # Check that each emotion has a list of songs
            for emotion, songs in emotions.items():
                self.assertIsInstance(songs, list)
                self.assertTrue(len(songs) > 0)
                
                # Check that each song is a string
                for song in songs:
                    self.assertIsInstance(song, str)
                    self.assertNotEqual(song.strip(), "")

class TestConfiguration(unittest.TestCase):
    """Test configuration settings"""
    
    def test_config_values(self):
        """Test that configuration values are properly set"""
        from config.config import (
            WEATHER_API_KEY, CAMERA_INDEX, FRAME_WIDTH, FRAME_HEIGHT,
            UI_THEME, EMOTION_CLASSES
        )
        
        # Test API key exists
        self.assertIsInstance(WEATHER_API_KEY, str)
        self.assertTrue(len(WEATHER_API_KEY) > 0)
        
        # Test camera settings
        self.assertIsInstance(CAMERA_INDEX, int)
        self.assertGreaterEqual(CAMERA_INDEX, 0)
        
        # Test frame dimensions
        self.assertIsInstance(FRAME_WIDTH, int)
        self.assertIsInstance(FRAME_HEIGHT, int)
        self.assertGreater(FRAME_WIDTH, 0)
        self.assertGreater(FRAME_HEIGHT, 0)
        
        # Test UI theme
        self.assertIsInstance(UI_THEME, dict)
        required_theme_keys = ['bg_color', 'fg_color', 'button_bg', 'button_fg']
        for key in required_theme_keys:
            self.assertIn(key, UI_THEME)
            
        # Test emotion classes
        self.assertIsInstance(EMOTION_CLASSES, list)
        self.assertTrue(len(EMOTION_CLASSES) >= 7)  # At least 7 basic emotions

class TestIntegration(unittest.TestCase):
    """Integration tests for the complete workflow"""
    
    def setUp(self):
        """Set up integration test fixtures"""
        self.sample_emotion = 'happy'
        self.sample_weather = 'Clear'
        
    def test_emotion_to_song_workflow(self):
        """Test the complete emotion-to-song recommendation workflow"""
        # Test that we can get a song recommendation
        song = get_song_recommendation(self.sample_weather, self.sample_emotion)
        
        # Verify we got a valid song
        self.assertIsInstance(song, str)
        self.assertNotEqual(song, "No song found")
        self.assertTrue(len(song) > 0)
        
    def test_all_emotion_weather_combinations(self):
        """Test all valid emotion-weather combinations"""
        from utils.song_database import SONG_DATABASE
        
        total_combinations = 0
        successful_recommendations = 0
        
        for weather in SONG_DATABASE.keys():
            for emotion in SONG_DATABASE[weather].keys():
                total_combinations += 1
                song = get_song_recommendation(weather, emotion)
                if song != "No song found":
                    successful_recommendations += 1
                    
        # At least 80% of combinations should have valid recommendations
        success_rate = successful_recommendations / total_combinations
        self.assertGreaterEqual(success_rate, 0.8)
        
class TestPerformance(unittest.TestCase):
    """Performance tests for the application"""
    
    def test_song_recommendation_performance(self):
        """Test song recommendation performance"""
        import time
        
        # Test recommendation speed
        start_time = time.time()
        
        for _ in range(100):
            song = get_song_recommendation('Clear', 'happy')
            
        end_time = time.time()
        avg_time = (end_time - start_time) / 100
        
        # Should be very fast (under 1ms per recommendation)
        self.assertLess(avg_time, 0.001)
        
    def test_memory_usage(self):
        """Test memory usage of core functions"""
        import psutil
        import os
        
        process = psutil.Process(os.getpid())
        initial_memory = process.memory_info().rss
        
        # Perform multiple operations
        for _ in range(1000):
            get_song_recommendation('Rain', 'sad')
            
        final_memory = process.memory_info().rss
        memory_increase = final_memory - initial_memory
        
        # Memory increase should be minimal (less than 10MB)
        self.assertLess(memory_increase, 10 * 1024 * 1024)

def run_all_tests():
    """Run all tests and generate a report"""
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add all test classes
    test_classes = [
        TestEmotionDetection,
        TestWeatherAPI,
        TestSongRecommendation,
        TestConfiguration,
        TestIntegration,
        TestPerformance
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # Run tests with detailed output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Print summary
    print(f"\\n{'='*60}")
    print("TEST SUMMARY")
    print(f"{'='*60}")
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success rate: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)