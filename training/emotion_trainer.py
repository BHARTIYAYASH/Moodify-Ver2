"""
Enhanced Emotion Detection Training and Evaluation Module
Based on testTrain2.py with improvements for comprehensive testing
"""

import os
import sys
import numpy as np
import pandas as pd
from deepface import DeepFace
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import seaborn as sns
import matplotlib.pyplot as plt
from tqdm import tqdm
import json
import time
from datetime import datetime

# Add project root to path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

from config.config import EMOTION_CLASSES, DEEPFACE_BACKEND, DEEPFACE_MODEL

class EmotionTrainer:
    def __init__(self, dataset_path=None, model_backend='retinaface', model_name='VGG-Face'):
        """
        Initialize the Emotion Trainer
        
        Args:
            dataset_path (str): Path to the dataset directory
            model_backend (str): DeepFace detector backend
            model_name (str): DeepFace model name
        """
        self.dataset_path = dataset_path or r"C:\Users\deole\Desktop\python\Faceproject.py\New folder\images\train"
        self.model_backend = model_backend
        self.model_name = model_name
        self.results = {
            'actual_emotions': [],
            'predicted_emotions': [],
            'processing_times': [],
            'skipped_images': 0,
            'errors': []
        }
        self.supported_formats = ('.png', '.jpg', '.jpeg', '.bmp', '.tiff')
        
    def validate_dataset(self):
        """Validate dataset structure and content"""
        if not os.path.exists(self.dataset_path):
            raise FileNotFoundError(f"Dataset path does not exist: {self.dataset_path}")
            
        emotion_dirs = [d for d in os.listdir(self.dataset_path) 
                       if os.path.isdir(os.path.join(self.dataset_path, d))]
        
        if not emotion_dirs:
            raise ValueError("No emotion directories found in dataset path")
            
        print(f"Found emotion directories: {emotion_dirs}")
        
        # Count images per emotion
        image_counts = {}
        for emotion in emotion_dirs:
            emotion_path = os.path.join(self.dataset_path, emotion)
            images = [f for f in os.listdir(emotion_path) 
                     if f.lower().endswith(self.supported_formats)]
            image_counts[emotion] = len(images)
            
        print("\\nImage counts per emotion:")
        for emotion, count in image_counts.items():
            print(f"  {emotion}: {count} images")
            
        return emotion_dirs, image_counts
        
    def process_single_image(self, img_path, actual_emotion):
        """
        Process a single image for emotion detection
        
        Args:
            img_path (str): Path to the image
            actual_emotion (str): Actual emotion label
            
        Returns:
            tuple: (predicted_emotion, processing_time, error_message)
        """
        try:
            start_time = time.time()
            
            # Analyze emotion using DeepFace
            result = DeepFace.analyze(
                img_path=img_path,
                actions=['emotion'],
                detector_backend=self.model_backend,
                enforce_detection=False,
                silent=True
            )
            
            processing_time = time.time() - start_time
            
            # Extract predicted emotion
            if isinstance(result, list) and len(result) > 0:
                predicted_emotion = result[0]['dominant_emotion']
                confidence_scores = result[0]['emotion']
            elif isinstance(result, dict):
                predicted_emotion = result['dominant_emotion']
                confidence_scores = result['emotion']
            else:
                raise ValueError(f"Unexpected result type: {type(result)}")
                
            return predicted_emotion, processing_time, None, confidence_scores
            
        except Exception as e:
            return None, 0, str(e), None
            
    def train_and_evaluate(self, save_results=True):
        """
        Train and evaluate the emotion detection model
        
        Args:
            save_results (bool): Whether to save results to file
            
        Returns:
            dict: Evaluation results
        """
        print("Starting emotion detection training and evaluation...")
        print(f"Using backend: {self.model_backend}")
        print(f"Using model: {self.model_name}")
        
        # Validate dataset
        emotion_dirs, image_counts = self.validate_dataset()
        
        # Reset results
        self.results = {
            'actual_emotions': [],
            'predicted_emotions': [],
            'processing_times': [],
            'confidence_scores': [],
            'skipped_images': 0,
            'errors': [],
            'image_counts': image_counts
        }
        
        total_images = sum(image_counts.values())
        print(f"\\nProcessing {total_images} images...")
        
        # Process images
        with tqdm(total=total_images, desc="Processing images") as pbar:
            for emotion in emotion_dirs:
                emotion_dir = os.path.join(self.dataset_path, emotion)
                
                for img_name in os.listdir(emotion_dir):
                    if not img_name.lower().endswith(self.supported_formats):
                        continue
                        
                    img_path = os.path.join(emotion_dir, img_name)
                    
                    predicted_emotion, processing_time, error, confidence = self.process_single_image(
                        img_path, emotion
                    )
                    
                    if error:
                        self.results['errors'].append({
                            'image_path': img_path,
                            'actual_emotion': emotion,
                            'error': error
                        })
                        self.results['skipped_images'] += 1
                    else:
                        self.results['actual_emotions'].append(emotion)
                        self.results['predicted_emotions'].append(predicted_emotion)
                        self.results['processing_times'].append(processing_time)
                        if confidence:
                            self.results['confidence_scores'].append(confidence)
                    
                    pbar.update(1)
        
        # Calculate metrics
        evaluation_results = self.calculate_metrics()
        
        # Save results if requested
        if save_results:
            self.save_results(evaluation_results)
            
        return evaluation_results
        
    def calculate_metrics(self):
        """Calculate evaluation metrics"""
        if not self.results['actual_emotions']:
            raise ValueError("No valid predictions to evaluate")
            
        actual = self.results['actual_emotions']
        predicted = self.results['predicted_emotions']
        
        # Basic metrics
        accuracy = accuracy_score(actual, predicted)
        
        # Confusion matrix
        cm = confusion_matrix(actual, predicted)
        
        # Classification report
        report = classification_report(actual, predicted, output_dict=True)
        
        # Processing statistics
        avg_processing_time = np.mean(self.results['processing_times'])
        
        evaluation_results = {
            'accuracy': accuracy,
            'confusion_matrix': cm,
            'classification_report': report,
            'avg_processing_time': avg_processing_time,
            'total_processed': len(actual),
            'total_skipped': self.results['skipped_images'],
            'error_rate': self.results['skipped_images'] / (len(actual) + self.results['skipped_images']),
            'emotion_labels': sorted(set(actual)),
            'timestamp': datetime.now().isoformat()
        }
        
        return evaluation_results
        
    def save_results(self, evaluation_results):
        """Save evaluation results to files"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        results_dir = os.path.join(project_root, 'training', 'results')
        os.makedirs(results_dir, exist_ok=True)
        
        # Save detailed results
        results_file = os.path.join(results_dir, f'evaluation_results_{timestamp}.json')
        
        # Convert numpy arrays to lists for JSON serialization
        json_results = evaluation_results.copy()
        json_results['confusion_matrix'] = evaluation_results['confusion_matrix'].tolist()
        
        with open(results_file, 'w') as f:
            json.dump(json_results, f, indent=2)
            
        # Save raw data
        raw_data = pd.DataFrame({
            'actual_emotion': self.results['actual_emotions'],
            'predicted_emotion': self.results['predicted_emotions'],
            'processing_time': self.results['processing_times']
        })
        
        csv_file = os.path.join(results_dir, f'raw_results_{timestamp}.csv')
        raw_data.to_csv(csv_file, index=False)
        
        print(f"\\nResults saved to:")
        print(f"  - {results_file}")
        print(f"  - {csv_file}")
        
    def plot_results(self, evaluation_results):
        """Create visualization plots"""
        # Set up the plotting style
        plt.style.use('default')
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        # 1. Confusion Matrix
        cm = evaluation_results['confusion_matrix']
        emotions = evaluation_results['emotion_labels']
        
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                   xticklabels=emotions, yticklabels=emotions,
                   ax=axes[0, 0])
        axes[0, 0].set_title(f'Confusion Matrix\\n(Accuracy: {evaluation_results["accuracy"]:.2%})')
        axes[0, 0].set_xlabel('Predicted Emotion')
        axes[0, 0].set_ylabel('Actual Emotion')
        
        # 2. Per-class metrics
        report = evaluation_results['classification_report']
        emotions_metrics = [report[emotion] for emotion in emotions if emotion in report]
        
        if emotions_metrics:
            precision = [m['precision'] for m in emotions_metrics]
            recall = [m['recall'] for m in emotions_metrics]
            f1_score = [m['f1-score'] for m in emotions_metrics]
            
            x = np.arange(len(emotions))
            width = 0.25
            
            axes[0, 1].bar(x - width, precision, width, label='Precision', alpha=0.8)
            axes[0, 1].bar(x, recall, width, label='Recall', alpha=0.8)
            axes[0, 1].bar(x + width, f1_score, width, label='F1-Score', alpha=0.8)
            
            axes[0, 1].set_xlabel('Emotions')
            axes[0, 1].set_ylabel('Score')
            axes[0, 1].set_title('Per-Class Metrics')
            axes[0, 1].set_xticks(x)
            axes[0, 1].set_xticklabels(emotions, rotation=45)
            axes[0, 1].legend()
            axes[0, 1].grid(True, alpha=0.3)
        
        # 3. Processing time distribution
        if self.results['processing_times']:
            axes[1, 0].hist(self.results['processing_times'], bins=30, alpha=0.7, color='skyblue')
            axes[1, 0].set_xlabel('Processing Time (seconds)')
            axes[1, 0].set_ylabel('Frequency')
            axes[1, 0].set_title(f'Processing Time Distribution\\n(Avg: {evaluation_results["avg_processing_time"]:.3f}s)')
            axes[1, 0].grid(True, alpha=0.3)
        
        # 4. Dataset statistics
        image_counts = self.results.get('image_counts', {})
        if image_counts:
            emotions_list = list(image_counts.keys())
            counts = list(image_counts.values())
            
            axes[1, 1].bar(emotions_list, counts, alpha=0.7, color='lightcoral')
            axes[1, 1].set_xlabel('Emotions')
            axes[1, 1].set_ylabel('Number of Images')
            axes[1, 1].set_title('Dataset Distribution')
            axes[1, 1].tick_params(axis='x', rotation=45)
            axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save plot
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        results_dir = os.path.join(project_root, 'training', 'results')
        os.makedirs(results_dir, exist_ok=True)
        plot_file = os.path.join(results_dir, f'evaluation_plots_{timestamp}.png')
        plt.savefig(plot_file, dpi=300, bbox_inches='tight')
        
        print(f"Plots saved to: {plot_file}")
        plt.show()
        
    def print_summary(self, evaluation_results):
        """Print evaluation summary"""
        print("\\n" + "="*60)
        print("EMOTION DETECTION EVALUATION SUMMARY")
        print("="*60)
        
        print(f"Accuracy: {evaluation_results['accuracy']:.2%}")
        print(f"Total Images Processed: {evaluation_results['total_processed']}")
        print(f"Images Skipped: {evaluation_results['total_skipped']}")
        print(f"Error Rate: {evaluation_results['error_rate']:.2%}")
        print(f"Average Processing Time: {evaluation_results['avg_processing_time']:.3f} seconds")
        
        print("\\nPer-Class Performance:")
        report = evaluation_results['classification_report']
        for emotion in evaluation_results['emotion_labels']:
            if emotion in report:
                metrics = report[emotion]
                print(f"  {emotion.capitalize():12} - Precision: {metrics['precision']:.3f}, "
                      f"Recall: {metrics['recall']:.3f}, F1: {metrics['f1-score']:.3f}")
        
        print("\\nOverall Metrics:")
        if 'weighted avg' in report:
            weighted = report['weighted avg']
            print(f"  Weighted Avg  - Precision: {weighted['precision']:.3f}, "
                  f"Recall: {weighted['recall']:.3f}, F1: {weighted['f1-score']:.3f}")

def main():
    """Main function for standalone execution"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Train and evaluate emotion detection model')
    parser.add_argument('--dataset', type=str, help='Path to dataset directory')
    parser.add_argument('--backend', type=str, default='retinaface', 
                       choices=['opencv', 'retinaface', 'mtcnn', 'ssd', 'dlib'],
                       help='Detector backend')
    parser.add_argument('--model', type=str, default='VGG-Face',
                       choices=['VGG-Face', 'Facenet', 'OpenFace', 'DeepFace'],
                       help='Model name')
    parser.add_argument('--no-plot', action='store_true', help='Skip plotting results')
    parser.add_argument('--no-save', action='store_true', help='Skip saving results')
    
    args = parser.parse_args()
    
    # Initialize trainer
    trainer = EmotionTrainer(
        dataset_path=args.dataset,
        model_backend=args.backend,
        model_name=args.model
    )
    
    try:
        # Run evaluation
        results = trainer.train_and_evaluate(save_results=not args.no_save)
        
        # Print summary
        trainer.print_summary(results)
        
        # Create plots
        if not args.no_plot:
            trainer.plot_results(results)
            
    except Exception as e:
        print(f"Training failed: {e}")
        return 1
        
    return 0

if __name__ == "__main__":
    exit(main())