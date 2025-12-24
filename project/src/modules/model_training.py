import os
import cv2
import cv2.face
import pickle
import numpy as np
import tkinter as tk
from pathlib import Path


class FaceModelTraining:
    """Phase 4: Face Model Training (AI Phase 2)"""
    
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.datasets_dir = os.path.join(data_dir, "datasets")
        self.models_dir = os.path.join(data_dir, "models")
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.recognizer = cv2.face.LBPHFaceRecognizer_create()
        os.makedirs(self.models_dir, exist_ok=True)
    
    def train_model(self, department, semester, progress_callback=None):
        """
        Train face recognition model for a specific department and semester
        
        Args:
            department: Department name
            semester: Semester name
            progress_callback: Callback function for progress updates
        
        Returns:
            (success, message)
        """
        dataset_path = os.path.join(self.datasets_dir, f"{department}_{semester}")
        
        if not os.path.exists(dataset_path):
            return False, f"Dataset not found for {department} {semester}"
        
        try:
            faces = []
            labels = []
            label_dict = {}
            current_label = 0
            
            # Iterate through student directories
            student_dirs = os.listdir(dataset_path)
            total_students = len(student_dirs)
            
            if total_students == 0:
                return False, "No students found in this department/semester"
            
            for idx, student_folder in enumerate(student_dirs):
                student_path = os.path.join(dataset_path, student_folder)
                
                if not os.path.isdir(student_path):
                    continue
                
                # Store mapping
                label_dict[current_label] = student_folder
                
                # Load images for this student
                image_files = [f for f in os.listdir(student_path) if f.endswith('.jpg')]
                
                for img_file in image_files:
                    img_path = os.path.join(student_path, img_file)
                    
                    try:
                        # Read image
                        image = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
                        
                        if image is None:
                            continue
                        
                        # Detect faces
                        detected_faces = self.face_cascade.detectMultiScale(image, 1.1, 3)
                        
                        if len(detected_faces) > 0:
                            # Take the largest face
                            (x, y, w, h) = detected_faces[0]
                            face_roi = image[y:y+h, x:x+w]
                            
                            # Resize to standard size
                            face_roi = cv2.resize(face_roi, (200, 200))
                            
                            faces.append(face_roi)
                            labels.append(current_label)
                    
                    except Exception as e:
                        print(f"Error processing {img_path}: {str(e)}")
                        continue
                
                current_label += 1
                
                # Progress callback
                if progress_callback:
                    progress_callback(idx + 1, total_students)
            
            if len(faces) == 0:
                return False, "No valid faces found in dataset"
            
            # Convert to numpy arrays
            faces = np.array(faces)
            labels = np.array(labels)
            
            # Train recognizer
            self.recognizer.train(faces, labels)
            
            # Save model - use normalized semester for model filename consistency
            semester_normalized = semester.replace(" ", "")
            
            # Save LBPH recognizer as XML file
            model_name = f"{department}_{semester_normalized}_model.xml"
            model_path = os.path.join(self.models_dir, model_name)
            self.recognizer.write(model_path)
            
            # Save label mapping as pickle
            label_file = os.path.join(self.models_dir, f"{department}_{semester_normalized}_labels.pkl")
            with open(label_file, 'wb') as f:
                pickle.dump(label_dict, f)
            
            return True, f"Model trained successfully for {department} {semester}\nFaces: {len(faces)}\nStudents: {current_label}"
        
        except Exception as e:
            return False, f"Error during training: {str(e)}"
    
    def model_exists(self, department, semester):
        """Check if model exists"""
        semester_normalized = semester.replace(" ", "")
        model_name = f"{department}_{semester_normalized}_model.xml"
        model_path = os.path.join(self.models_dir, model_name)
        return os.path.exists(model_path)
    
    def get_available_models(self):
        """Get list of available trained models"""
        models = []
        if os.path.exists(self.models_dir):
            for file in os.listdir(self.models_dir):
                if file.endswith('_model.pkl'):
                    # Extract department and semester
                    parts = file.replace('_model.pkl', '').rsplit('_', 1)
                    if len(parts) == 2:
                        models.append((parts[0], parts[1]))
        return models
    
    def load_model(self, department, semester):
        """Load trained model"""
        semester_normalized = semester.replace(" ", "")
        model_name = f"{department}_{semester_normalized}_model.xml"
        model_path = os.path.join(self.models_dir, model_name)
        labels_path = os.path.join(self.models_dir, f"{department}_{semester_normalized}_labels.pkl")
        
        if not os.path.exists(model_path) or not os.path.exists(labels_path):
            return None, None
        
        try:
            # Load recognizer from XML
            self.recognizer.read(model_path)
            
            # Load label dictionary from pickle
            with open(labels_path, 'rb') as f:
                label_dict = pickle.load(f)
            
            return self.recognizer, label_dict
        except Exception as e:
            print(f"Error loading model: {str(e)}")
            return None, None


class ModelTrainingWindow:
    """GUI for Model Training"""

    def __init__(self, root, department, semester, callback_back=None):
        self.root = root
        self.department = department
        self.semester = semester
        self.callback_back = callback_back
        self.training = FaceModelTraining()
        self.setup_window()
    
    def setup_window(self):
        """Setup training window"""
        self.root.title(f"Model Training - {self.department} {self.semester}")
        self.root.geometry("500x300")
        
        # Title
        title = tk.Label(
            self.root,
            text=f"Train Face Recognition Model\n{self.department} - {self.semester}",
            font=("Arial", 12, "bold"),
            bg="lightblue",
            pady=10
        )
        title.pack(fill=tk.X)
        
        # Main frame
        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.pack(expand=True, fill=tk.BOTH)
        
        # Info
        info_label = tk.Label(
            frame,
            text="This will train an AI model using all registered student faces.\n\n"
                 "The training process may take a few minutes depending on the number of students.",
            font=("Arial", 10),
            justify=tk.LEFT
        )
        info_label.pack(pady=20)
        
        # Progress bar
        self.progress_var = tk.IntVar()
        self.progress_bar = tk.Scale(
            frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            variable=self.progress_var,
            state=tk.DISABLED
        )
        self.progress_bar.pack(fill=tk.X, pady=10)
        
        # Status label
        self.status_label = tk.Label(
            frame,
            text="Ready to start training",
            font=("Arial", 9),
            fg="blue"
        )
        self.status_label.pack()
        
        # Buttons
        button_frame = tk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        self.train_btn = tk.Button(
            button_frame,
            text="Start Training",
            command=self.start_training,
            font=("Arial", 10),
            bg="green",
            fg="white",
            width=20
        )
        self.train_btn.pack(side=tk.LEFT, padx=5)
        
        self.cancel_btn = tk.Button(
            button_frame,
            text="Cancel",
            command=self.root.quit,
            font=("Arial", 10),
            bg="red",
            fg="white",
            width=20
        )
        self.cancel_btn.pack(side=tk.LEFT, padx=5)
        
        # Back button to return to faculty dashboard
        back_btn = tk.Button(
            button_frame,
            text="Back",
            command=self._go_back,
            font=("Arial", 10),
            bg="gray",
            fg="white",
            width=10
        )
        back_btn.pack(side=tk.LEFT, padx=5)

    def _go_back(self):
        if self.callback_back:
            try:
                self.callback_back()
            except Exception:
                pass
        else:
            self.root.quit()
    
    def start_training(self):
        """Start training"""
        import threading
        thread = threading.Thread(target=self._train_thread)
        thread.start()
    
    def _train_thread(self):
        """Training thread"""
        self.train_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Training in progress...", fg="orange")
        
        def progress_callback(current, total):
            self.progress_var.set(int((current / total) * 100))
            self.status_label.config(text=f"Processing student {current}/{total}")
            self.root.update()
        
        success, message = self.training.train_model(
            self.department,
            self.semester,
            progress_callback
        )
        
        self.train_btn.config(state=tk.NORMAL)
        
        if success:
            self.status_label.config(text=message, fg="green")
            self.progress_var.set(100)
        else:
            self.status_label.config(text=f"Error: {message}", fg="red")
            self.progress_var.set(0)


if __name__ == "__main__":
    import tkinter as tk
    root = tk.Tk()
    window = ModelTrainingWindow(root, "CSE", "Sem 1")
    root.mainloop()
