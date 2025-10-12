import os
from deepface import DeepFace
from sklearn.metrics import accuracy_score, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt
from tqdm import tqdm

# Path to the main directory containing emotion subdirectories
main_dir = r"C:\Users\deole\Desktop\python\Faceproject.py\New folder\images\train"

actual_emotions = []
predicted_emotions = []
skipped_images = 0

# Iterate through emotion directories
for emotion in os.listdir(main_dir):
    emotion_dir = os.path.join(main_dir, emotion)
    if not os.path.isdir(emotion_dir):
        continue
    
    # Iterate through images in each emotion directory
    for img_name in tqdm(os.listdir(emotion_dir), desc=f"Processing {emotion}"):
        img_path = os.path.join(emotion_dir, img_name)
        if not img_path.lower().endswith(('.png', '.jpg', '.jpeg')):
            continue
        
        try:
            # Analyze emotion using DeepFace with RetinaFace backend
            result = DeepFace.analyze(img_path=img_path, 
                                      actions=['emotion'], 
                                      detector_backend='retinaface',
                                      enforce_detection=False)
            
            # Extract predicted emotion
            if isinstance(result, list):
                predicted_emotion = result[0]['dominant_emotion']
            elif isinstance(result, dict):
                predicted_emotion = result['dominant_emotion']
            else:
                raise ValueError(f"Unexpected result type: {type(result)}")
            
            actual_emotions.append(emotion)
            predicted_emotions.append(predicted_emotion)
            
        except Exception as e:
            print(f"Error processing {img_path}: {e}")
            skipped_images += 1

# Calculate accuracy
accuracy = accuracy_score(actual_emotions, predicted_emotions)
print(f"\nEmotion Detection Accuracy: {accuracy:.2%}")
print(f"Skipped images: {skipped_images}")

# Create confusion matrix
cm = confusion_matrix(actual_emotions, predicted_emotions)
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=sorted(set(actual_emotions)), 
            yticklabels=sorted(set(actual_emotions)))
plt.title('Confusion Matrix of Emotion Detection (RetinaFace)')
plt.xlabel('Predicted Emotion')
plt.ylabel('Actual Emotion')
plt.tight_layout()
plt.show()