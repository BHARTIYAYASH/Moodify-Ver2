# Song recommendation database based on weather and emotion

SONG_DATABASE = {
    'Clear': {
        'angry': ["Ziddi Dil", "Bekhayali", "Break Stuff"],
        'disgust': ["Channa Mereya", "Agar Tum Saath Ho", "Mehngai Dayain"],
        'fear': ["Kabira", "Rabtaa", "Tere Bin"],
        'happy': ["Yeh Ishq Hai", "Galliyan", "Jee Le Zara"],
        'sad': ["Khairiyat", "Tum Hi Ho", "Channa Mereya"],
        'surprise': ["Dilli Wali Girlfriend", "Aaj Ki Raat", "Chaiyya Chaiyya"],
        'neutral': ["Ilahi", "Tum Ho", "Ae Zindagi Gale Laga Le"]
    },
    'Clouds': {
        'angry': ["Break Stuff", "Zinda", "Sadda Haq"],
        'disgust': ["Agar Tum Saath Ho", "Phir Bhi Tumko Chahunga", "Kyun"],
        'fear': ["Kabira", "Ae Dil Hai Mushkil", "Mann Mera"],
        'happy': ["Pyar Hua Ikrar Hua", "Tum Jo Aaye", "Aaj Kal Zindagi"],
        'sad': ["Channa Mereya", "Tum Hi Ho", "Jiya Re"],
        'surprise': ["Phir Le Aaya Dil", "Tera Ban Jaunga", "Tum Jo Mil Gaye Ho"],
        'neutral': ["Tum Ho", "Tum Mile", "Kahi Toh Hogi Vo"]
    },
    'Rain': {
        'angry': ["Kabhi Jo Baadal Barse", "Zinda", "Jo Bhi Mai"],
        'disgust': ["Aaj Phir Tum Pe", "Zehnaseeb", "Kyun"],
        'fear': ["Ae Dil Hai Mushkil", "Nadaan Parindey", "Phir Le Aaya Dil"],
        'happy': ["Pyar Hua Ikrar Hua", "Aaj Kal Tere Mere", "Jee Le Zara"],
        'sad': ["Tum Hi Ho", "Rimjhim Gire Sawan", "Bekhayali"],
        'surprise': ["Barso Re Megha", "Chaiyya Chaiyya", "BIntehan"],
        'neutral': ["Jaane Tu... Ya Jaane Na", "Tum Ho", "Tum Hi Ho"]
    },
    'Drizzle': {
        'angry': ["Shoutout At Lokhandwala", "Bekhayali", "Jo Bhi Mai"],
        'disgust': ["Mehngai Dayain", "Kabira", "Kyun"],
        'fear': ["Rabtaa", "Zehenaseeb", "Phir Le Aaya Dil"],
        'happy': ["Aaj Kal Tere Mere", "Tum Jo Aaye", "Jee Le Zara"],
        'sad': ["Rimjhim Gire Sawan", "Tadap Tadap", "Bekhayali"],
        'surprise': ["Chaiyya Chaiyya", "Tera Ban Jaunga", "BIntehan"],
        'neutral': ["Tum Ho", "Tum Mile", "Tum Hi Ho"]
    },
    'Thunderstorm': {
        'angry': ["Zinda", "Sadda Haq", "Jo Bhi Mai"],
        'disgust': ["Zehnaseeb", "Phir Bhi Tumko Chahunga", "Kyun"],
        'fear': ["Nadaan Parindey", "Tere Bin", "Mann Mera"],
        'happy': ["Galliyan", "Jee Le Zara", "Aaj Kal Zindagi"],
        'sad': ["Tum Hi Ho", "Jiya Re", "Bekhayali"],
        'surprise': ["Aaj Ki Raat", "Tum Jo Mil Gaye Ho", "BIntehan"],
        'neutral': ["kyun", "Kahi Toh Hogi Vo", "Tum Hi Ho"]
    },
    'Snow': {
        'angry': ["Teri Deewani", "Bekhayali", "Sadda Haq"],
        'disgust': ["Kaise Mujhe", "Phir Bhi Tumko Chahunga", "Mehngai Dayain"],
        'fear': ["Tere Bin", "Mann Mera", "Zehenaseeb"],
        'happy': ["Yeh Haseen Wadiya", "Tum Jo Aaye", "Galliyan"],
        'sad': ["Tum Bin Jiy Jaye Kaise", "Tadap Tadap", "Jiya Re"],
        'surprise': ["Tum Jo Mil Gaye Ho", "Tera Ban Jaunga", "Aaj Ki Raat"],
        'neutral': ["Ae Zindagi Gale Laga Le", "Tum Mile", "Kahi Toh Hogi Vo"]
    },
    'Mist': {
        'angry': ["Bekhayali", "Jo Bhi Mai", "Teri Deewani"],
        'disgust': ["Kabira", "Kaise Mujhe", "Kyun"],
        'fear': ["Mann Mera", "Tere Bin", "Zehenaseeb"],
        'happy': ["Tum Jo Aaye", "Yeh Haseen Wadiya", "Jee Le Zara"],
        'sad': ["Tadap Tadap", "Tum Bin Jiy Jaye Kaise", "Rimjhim Gire Sawan"],
        'surprise': ["Tera Ban Jaunga", "Tum Jo Mil Gaye Ho", "BIntehan"],
        'neutral': ["Tum Mile", "Ae Zindagi Gale Laga Le", "Tum Ho"]
    },
    'Fog': {
        'angry': ["Sadda Haq", "Bekhayali", "Zinda"],
        'disgust': ["Phir Bhi Tumko Chahunga", "Kabira", "Kaise Mujhe"],
        'fear': ["Zehenaseeb", "Mann Mera", "Nadaan Parindey"],
        'happy': ["Aaj Kal Zindagi", "Tum Jo Aaye", "Galliyan"],
        'sad': ["Jiya Re", "Tadap Tadap", "Tum Hi Ho"],
        'surprise': ["Tum Jo Mil Gaye Ho", "Tera Ban Jaunga", "Chaiyya Chaiyya"],
        'neutral': ["Kahi Toh Hogi Vo", "Tum Mile", "kyun"]
    },
    'Smoke': {
        'angry': ["Jo Bhi Mai", "Bekhayali", "Zinda"],
        'disgust': ["Kyun", "Kaise Mujhe", "Phir Bhi Tumko Chahunga"],
        'fear': ["Phir Le Aaya Dil", "Mann Mera", "Tere Bin"],
        'happy': ["Jee Le Zara", "Galliyan", "Tum Jo Aaye"],
        'sad': ["Bekhayali", "Tum Hi Ho", "Tadap Tadap"],
        'surprise': ["BIntehan", "Tera Ban Jaunga", "Aaj Ki Raat"],
        'neutral': ["Tum Hi Ho", "Tum Mile", "Ae Zindagi Gale Laga Le"]
    }
}

def get_song_recommendation(weather, emotion):
    """
    Get song recommendation based on weather and emotion
    
    Args:
        weather (str): Current weather condition
        emotion (str): Detected emotion
    
    Returns:
        str: Recommended song name
    """
    if weather in SONG_DATABASE and emotion in SONG_DATABASE[weather]:
        songs = SONG_DATABASE[weather][emotion]
        return songs[0] if songs else "No song found"
    else:
        return "No song found"

def get_all_songs_for_emotion(emotion):
    """Get all songs for a specific emotion across all weather conditions"""
    songs = []
    for weather_songs in SONG_DATABASE.values():
        if emotion in weather_songs:
            songs.extend(weather_songs[emotion])
    return list(set(songs))  # Remove duplicates

def get_all_songs_for_weather(weather):
    """Get all songs for a specific weather condition across all emotions"""
    if weather in SONG_DATABASE:
        songs = []
        for emotion_songs in SONG_DATABASE[weather].values():
            songs.extend(emotion_songs)
        return list(set(songs))  # Remove duplicates
    return []