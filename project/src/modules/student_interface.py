import tkinter as tk
from tkinter import messagebox, ttk
import cv2
import threading


class StudentInterface:
    """Phase 7: Student Interface"""
    
    def __init__(self, camera_callback=None):
        self.camera_callback = camera_callback
        self.recognized = False
    
    def start_camera(self, student_id=None):
        """Start camera for student"""
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            return False, "Webcam not found"
        
        try:
            ret, frame = cap.read()
            if ret:
                cap.release()
                return True, "Camera is working"
            else:
                cap.release()
                return False, "Unable to capture frame"
        
        except Exception as e:
            cap.release()
            return False, f"Error: {str(e)}"
    
    def show_confirmation(self, student_info, confidence):
        """Show attendance confirmation"""
        if confidence >= 60:
            status = "✓ PRESENT"
            color = "green"
        else:
            status = "? UNCERTAIN"
            color = "orange"
        
        return status, color, confidence


class StudentWindow:
    """Student Interface GUI"""

    def __init__(self, root, callback_back=None):
        self.root = root
        self.callback_back = callback_back
        self.interface = StudentInterface()
        self.setup_window()
    
    def setup_window(self):
        """Setup student window"""
        self.root.title("Face Recognition Attendance System - Student")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Apply a simple ttk style
        style = ttk.Style()
        try:
            style.theme_use('clam')
        except Exception:
            pass

        # Header
        header = ttk.Frame(self.root, padding=(10, 8))
        header.pack(fill=tk.X)

        title = ttk.Label(
            header,
            text="Mark Your Attendance",
            font=("Arial", 16, "bold"),
            foreground="#1b5e20"
        )
        title.pack()

        # Main frame
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(expand=True, fill=tk.BOTH)

        # Top area: camera preview + instructions
        top_frame = ttk.Frame(main_frame)
        top_frame.pack(fill=tk.X, pady=(0, 12))

        # Camera preview placeholder
        preview_frame = ttk.LabelFrame(top_frame, text="Camera Preview")
        preview_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        self.canvas = tk.Canvas(preview_frame, width=220, height=180, bg="#f0f0f0", highlightthickness=0)
        self.canvas.create_text(110, 90, text="No Preview", fill="#888", font=("Arial", 12))
        self.canvas.pack(padx=8, pady=8)

        # Instructions
        instr_frame = ttk.LabelFrame(top_frame, text="Instructions")
        instr_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        instructions = ttk.Label(
            instr_frame,
            text="1. Position yourself in front of the camera.\n2. Ensure good lighting.\n3. Click Start to recognize.",
            font=("Arial", 10),
            justify=tk.LEFT
        )
        instructions.pack(padx=8, pady=8)

        # Status frames
        status_row = ttk.Frame(main_frame)
        status_row.pack(fill=tk.X)

        # Camera status
        status_frame = ttk.LabelFrame(status_row, text="Camera Status")
        status_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))

        self.status_label = ttk.Label(status_frame, text="Camera: Not initialized", font=("Arial", 10))
        self.status_label.pack(padx=8, pady=12)

        # Attendance status
        attendance_frame = ttk.LabelFrame(status_row, text="Attendance Status")
        attendance_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.attendance_label = ttk.Label(attendance_frame, text="Status: Waiting...", font=("Arial", 12, "bold"), foreground="#ff9800")
        self.attendance_label.pack(padx=8, pady=12)

        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=(10, 0))

        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=12)

        check_cam_btn = ttk.Button(button_frame, text="Check Camera", command=self.check_camera)
        check_cam_btn.pack(side=tk.LEFT, padx=5)

        start_btn = ttk.Button(button_frame, text="Start Recognition", command=self.start_recognition)
        start_btn.pack(side=tk.LEFT, padx=5)

        exit_btn = ttk.Button(button_frame, text="Exit", command=self.root.quit)
        exit_btn.pack(side=tk.LEFT, padx=5)

        back_btn = ttk.Button(button_frame, text="Back", command=self._go_back)
        back_btn.pack(side=tk.LEFT, padx=5)

    def _go_back(self):
        if self.callback_back:
            try:
                self.callback_back()
            except Exception:
                pass
        else:
            self.root.quit()
    
    def check_camera(self):
        """Check if camera is working"""
        success, message = self.interface.start_camera()
        
        if success:
            self.status_label.config(text="Camera: ✓ Working")
            messagebox.showinfo("Camera Status", "Camera is working properly!")
        else:
            self.status_label.config(text="Camera: ✗ Not Found")
            messagebox.showerror("Camera Error", message)
    
    def start_recognition(self):
        """Start face recognition"""
        self.status_label.config(text="Camera: Initializing...")
        self.attendance_label.config(text="Status: Scanning...")
        self.progress.start(10)
        
        thread = threading.Thread(target=self._recognition_thread, daemon=True)
        thread.start()
    
    def _recognition_thread(self):
        """Recognition thread"""
        success, message = self.interface.start_camera()
        
        if not success:
            self.status_label.config(text="Camera: ✗ Error")
            self.attendance_label.config(text="Status: Camera Error")
            messagebox.showerror("Error", message)
            self.progress.stop()
            return
        
        self.status_label.config(text="Camera: ✓ Active")
        
        # Simulate face recognition
        import time
        time.sleep(2)
        
        # Simulated confidence value (in real app this comes from recognition)
        confidence = 87
        status, color, conf = self.interface.show_confirmation(None, confidence)

        # Update UI
        self.attendance_label.config(text=f"{status} ({conf}%)\nYour attendance has been marked!", foreground=color)
        self.progress.stop()
        messagebox.showinfo("Success", "Your attendance has been marked successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    window = StudentWindow(root)
    root.mainloop()
