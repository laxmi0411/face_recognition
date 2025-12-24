import tkinter as tk
from tkinter import messagebox, ttk
import cv2
import os
import json
from datetime import datetime
import threading


class StudentRegistration:
    """Phase 3: Student Registration & Dataset Creation"""
    
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.datasets_dir = os.path.join(data_dir, "datasets")
        self.student_info_file = "student_info.json"
        self.init_directories()
    
    def init_directories(self):
        """Initialize required directories"""
        os.makedirs(self.datasets_dir, exist_ok=True)
    
    def register_student(self, student_id, student_name, department, semester, num_images=20):
        """
        Register student and capture face images
        
        Args:
            student_id: Student ID
            student_name: Student name
            department: Department name
            semester: Semester
            num_images: Number of images to capture (default: 20)
        
        Returns:
            (success, message)
        """
        # Create student dataset directory
        student_dir = os.path.join(
            self.datasets_dir,
            f"{department}_{semester}",
            f"{student_id}_{student_name}"
        )
        
        try:
            os.makedirs(student_dir, exist_ok=True)
        except Exception as e:
            return False, f"Error creating directory: {str(e)}"
        
        # Initialize webcam
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return False, "Webcam not found"
        
        # Load face cascade
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
        captured_images = 0
        
        try:
            while captured_images < num_images:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Flip frame horizontally for a mirror view
                frame = cv2.flip(frame, 1)
                
                # Convert to grayscale for face detection
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_cascade.detectMultiScale(gray, 1.3, 5)
                
                for (x, y, w, h) in faces:
                    # Draw rectangle around face
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                    
                    # Save face image
                    face_roi = frame[y:y+h, x:x+w]
                    img_name = os.path.join(student_dir, f"{student_id}_{captured_images}.jpg")
                    cv2.imwrite(img_name, face_roi)
                    captured_images += 1
                    
                    # Display capture count
                    cv2.putText(
                        frame,
                        f"Captured: {captured_images}/{num_images}",
                        (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 255, 0),
                        2
                    )
                
                # Show frame
                cv2.imshow(f"Capturing faces for {student_name}", frame)
                
                # Press 'q' to quit or wait for auto-capture
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            
            cap.release()
            cv2.destroyAllWindows()
            
            # Save student info
            self.save_student_info(student_id, student_name, department, semester)
            
            if captured_images >= num_images:
                return True, f"Student registered successfully! Captured {captured_images} images."
            else:
                return True, f"Registration completed. Captured {captured_images} images (requested {num_images})"
        
        except Exception as e:
            cap.release()
            cv2.destroyAllWindows()
            return False, f"Error during registration: {str(e)}"
    
    def save_student_info(self, student_id, student_name, department, semester):
        """Save student information to JSON"""
        try:
            # Load existing data
            if os.path.exists(self.student_info_file):
                with open(self.student_info_file, 'r') as f:
                    data = json.load(f)
            else:
                data = {}
            
            # Add new student
            key = f"{student_id}_{department}_{semester}"
            data[key] = {
                "student_id": student_id,
                "name": student_name,
                "department": department,
                "semester": semester,
                "registered_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # Save
            with open(self.student_info_file, 'w') as f:
                json.dump(data, f, indent=4)
        
        except Exception as e:
            print(f"Error saving student info: {str(e)}")
    
    def get_registered_students(self, department, semester):
        """Get list of registered students"""
        student_dir = os.path.join(self.datasets_dir, f"{department}_{semester}")
        
        if not os.path.exists(student_dir):
            return []
        
        students = []
        for folder in os.listdir(student_dir):
            if os.path.isdir(os.path.join(student_dir, folder)):
                students.append(folder)
        
        return students


class StudentRegistrationWindow:
    """GUI for Student Registration"""

    def __init__(self, root, department, semester, callback_back=None):
        self.root = root
        self.department = department
        self.semester = semester
        self.callback_back = callback_back
        self.registration = StudentRegistration()
        self.setup_window()
    
    def setup_window(self):
        """Setup registration window"""
        self.root.title(f"Student Registration - {self.department} {self.semester}")
        self.root.geometry("550x600")
        
        # Title
        title = tk.Label(
            self.root,
            text=f"Register Student - {self.department} {self.semester}",
            font=("Arial", 12, "bold"),
            bg="lightblue",
            pady=10
        )
        title.pack(fill=tk.X)
        
        # Main frame
        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.pack(expand=True, fill=tk.BOTH)
        
        # Student ID
        tk.Label(frame, text="Student ID:", font=("Arial", 10)).pack(anchor="w")
        self.student_id_entry = tk.Entry(frame, font=("Arial", 10), width=40)
        self.student_id_entry.pack(pady=5, fill=tk.X)
        
        # Student Name
        tk.Label(frame, text="Student Name:", font=("Arial", 10)).pack(anchor="w", pady=(10, 0))
        self.student_name_entry = tk.Entry(frame, font=("Arial", 10), width=40)
        self.student_name_entry.pack(pady=5, fill=tk.X)
        
        # Number of images
        tk.Label(frame, text="Number of Images to Capture:", font=("Arial", 10)).pack(anchor="w", pady=(10, 0))
        self.num_images_var = tk.StringVar(value="20")
        num_images_spinbox = tk.Spinbox(
            frame,
            from_=10,
            to=50,
            textvariable=self.num_images_var,
            font=("Arial", 10)
        )
        num_images_spinbox.pack(pady=5, fill=tk.X)
        
        # Instructions
        instructions = tk.Label(
            frame,
            text="Instructions:\n1. Ensure good lighting\n2. Face the camera directly\n3. Camera will auto-capture images",
            font=("Arial", 9),
            bg="lightyellow",
            justify=tk.LEFT,
            padx=10,
            pady=10
        )
        instructions.pack(pady=20, fill=tk.BOTH)
        
        # Buttons
        button_frame = tk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        start_btn = tk.Button(
            button_frame,
            text="Start Registration",
            command=self.start_registration,
            font=("Arial", 10),
            bg="green",
            fg="white",
            width=20
        )
        start_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = tk.Button(
            button_frame,
            text="Cancel",
            command=self.root.quit,
            font=("Arial", 10),
            bg="red",
            fg="white",
            width=20
        )
        cancel_btn.pack(side=tk.LEFT, padx=5)
        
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
    
    def start_registration(self):
        """Start student registration"""
        student_id = self.student_id_entry.get()
        student_name = self.student_name_entry.get()
        num_images = int(self.num_images_var.get())
        
        if not student_id or not student_name:
            messagebox.showerror("Error", "Please enter Student ID and Name")
            return
        
        # Run registration in a separate thread
        thread = threading.Thread(
            target=self._register_thread,
            args=(student_id, student_name, num_images)
        )
        thread.start()
    
    def _register_thread(self, student_id, student_name, num_images):
        """Registration thread"""
        success, message = self.registration.register_student(
            student_id,
            student_name,
            self.department,
            self.semester,
            num_images
        )
        
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)


if __name__ == "__main__":
    root = tk.Tk()
    window = StudentRegistrationWindow(root, "CSE", "Sem 1")
    root.mainloop()
