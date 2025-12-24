import cv2
import cv2.face
import pickle
import os
import numpy as np


class FaceRecognition:
    """Phase 5: Real-Time Face Recognition (AI Phase 3)"""
    
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.models_dir = os.path.join(data_dir, "models")
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.recognizer = None
        self.label_dict = {}
    
    def load_model(self, department, semester):
        """Load trained model"""
        semester_normalized = semester.replace(" ", "")
        model_name = f"{department}_{semester_normalized}_model.xml"
        model_path = os.path.join(self.models_dir, model_name)
        labels_path = os.path.join(self.models_dir, f"{department}_{semester_normalized}_labels.pkl")
        
        if not os.path.exists(model_path) or not os.path.exists(labels_path):
            return False, "Model not found"
        
        try:
            # Load LBPH recognizer from XML file
            self.recognizer = cv2.face.LBPHFaceRecognizer_create()
            self.recognizer.read(model_path)
            
            # Load label dictionary
            with open(labels_path, 'rb') as f:
                self.label_dict = pickle.load(f)
            
            return True, "Model loaded successfully"
        
        except Exception as e:
            return False, f"Error loading model: {str(e)}"
    
    def recognize_faces(self, frame, confidence_threshold=50):
        """
        Recognize faces in a frame
        
        Args:
            frame: Input frame from camera
            confidence_threshold: Confidence threshold for recognition
        
        Returns:
            List of (label, confidence, x, y, w, h) for recognized faces
        """
        if self.recognizer is None:
            return []
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 3)
        
        recognized_faces = []
        
        for (x, y, w, h) in faces:
            face_roi = gray[y:y+h, x:x+w]
            face_roi = cv2.resize(face_roi, (200, 200))
            
            try:
                label, confidence = self.recognizer.predict(face_roi)
                
                # Get student name from label
                if label in self.label_dict:
                    student_info = self.label_dict[label]
                    confidence = 100 - int(confidence)
                    
                    recognized_faces.append({
                        'label': label,
                        'student_info': student_info,
                        'confidence': confidence,
                        'x': x,
                        'y': y,
                        'w': w,
                        'h': h
                    })
            
            except Exception as e:
                print(f"Error recognizing face: {str(e)}")
        
        return recognized_faces
    
    def draw_faces(self, frame, recognized_faces):
        """
        Draw rectangles and labels on frame
        
        Args:
            frame: Input frame
            recognized_faces: List of recognized faces
        
        Returns:
            Frame with drawn faces
        """
        frame = frame.copy()
        
        for face in recognized_faces:
            x, y, w, h = face['x'], face['y'], face['w'], face['h']
            confidence = face['confidence']
            student_info = face['student_info']
            
            # Draw rectangle
            if confidence > 60:
                color = (0, 255, 0)  # Green for high confidence
            else:
                color = (0, 165, 255)  # Orange for medium confidence
            
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            
            # Draw label
            label_text = f"{student_info} ({confidence}%)"
            cv2.putText(
                frame,
                label_text,
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                color,
                2
            )
        
        return frame
    
    def capture_attendance(self, department, semester):
        """
        Real-time face recognition for attendance
        
        Args:
            department: Department name
            semester: Semester name
        
        Returns:
            Dictionary of recognized students {student_info: confidence}
        """
        success, message = self.load_model(department, semester)
        if not success:
            return None, message
        
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return None, "Webcam not found"
        
        recognized_students = {}
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                frame = cv2.flip(frame, 1)
                
                # Recognize faces
                faces = self.recognize_faces(frame)
                
                # Store recognized students
                for face in faces:
                    if face['confidence'] > 60:  # High confidence threshold
                        student_info = face['student_info']
                        if student_info not in recognized_students:
                            recognized_students[student_info] = face['confidence']
                
                # Draw on frame
                frame = self.draw_faces(frame, faces)
                
                # Display info
                cv2.putText(
                    frame,
                    f"Recognized: {len(recognized_students)} students",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )
                
                cv2.putText(
                    frame,
                    "Press 'q' to stop or 's' to save attendance",
                    (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 255),
                    1
                )
                
                # Show frame
                cv2.imshow(f"Face Recognition - {department} {semester}", frame)
                
                # Keyboard input
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    break
            
            cap.release()
            cv2.destroyAllWindows()
            
            return recognized_students, "Recognition completed successfully"
        
        except Exception as e:
            cap.release()
            cv2.destroyAllWindows()
            return None, f"Error during recognition: {str(e)}"


if __name__ == "__main__":
    recognition = FaceRecognition()
    success, msg = recognition.load_model("CSE", "Sem1")
    print(msg)
