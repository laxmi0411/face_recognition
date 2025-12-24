import tkinter as tk
from tkinter import messagebox
import sys
import os

# Add modules directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'modules'))

from login import LoginWindow
from faculty_dashboard import FacultyDashboard
from student_interface import StudentWindow
from student_registration import StudentRegistrationWindow
from model_training import ModelTrainingWindow
from face_recognition import FaceRecognition
from attendance_manager import AttendanceManager


class MainApplication:
    """Main Application Controller"""
    
    def __init__(self, root):
        self.root = root
        self.root.geometry("700x600")
        self.current_frame = None
        self.current_user = None
        self.login_window = None
        self.attendance_manager = AttendanceManager()
        self.face_recognition = FaceRecognition()
        
        # Start login
        self.show_login()
    
    def show_login(self):
        """Show login screen"""
        self.clear_window()
        self.login_window = LoginWindow(
            self.root,
            self.on_login_success
        )
    
    def on_login_success(self, username, role):
        """Handle successful login"""
        self.clear_window()
        self.current_user = username
        
        if role == "Faculty":
            self.show_faculty_dashboard(username)
        elif role == "Student":
            self.show_student_interface()
        else:
            messagebox.showerror("Error", "Unknown role")
    
    def show_faculty_dashboard(self, username):
        """Show faculty dashboard"""
        self.clear_window()
        self.current_frame = FacultyDashboard(
            self.root,
            username,
            self.on_start_attendance,
            self.show_model_training,
            self.show_login,
            self.show_student_registration,
            self.show_attendance_file
        )

    def show_attendance_file(self, department, semester):
        """Ensure attendance file exists and open it (Windows)"""
        try:
            # Normalize semester naming if needed
            filepath = self.attendance_manager.create_attendance_file(department, semester)
            if not filepath:
                messagebox.showerror("Error", "Unable to create/open attendance file")
                return

            # Use os.startfile on Windows to open the file with default associated app
            try:
                os.startfile(filepath)
            except Exception as e:
                messagebox.showerror("Error", f"Could not open file: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error opening attendance file: {str(e)}")
    
    def show_student_interface(self):
        """Show student interface"""
        self.clear_window()
        self.current_frame = StudentWindow(self.root, callback_back=self.show_login)
    
    def show_student_registration(self, department, semester):
        """Show student registration"""
        self.clear_window()
        self.current_frame = StudentRegistrationWindow(
            self.root,
            department,
            semester,
            callback_back=lambda: self.show_faculty_dashboard(self.current_user)
        )
    
    def show_model_training(self, department, semester):
        """Show model training"""
        self.clear_window()
        self.current_frame = ModelTrainingWindow(
            self.root,
            department,
            semester,
            callback_back=lambda: self.show_faculty_dashboard(self.current_user)
        )
    
    def on_start_attendance(self, department, semester):
        """Start attendance"""
        # Check if model exists (normalize semester name: "Sem 1" -> "Sem1")
        semester_normalized = semester.replace(" ", "")
        model_file = f"data/models/{department}_{semester_normalized}_model.xml"
        
        if not os.path.exists(model_file):
            response = messagebox.askyesno(
                "Model Not Found",
                f"Trained model not found for {department} {semester}.\n\n"
                f"Do you want to:\n"
                f"Yes - Register students and train model\n"
                f"No - Cancel attendance"
            )
            
            if response:
                self.show_student_registration(department, semester)
            return
        
        # Start face recognition
        self._run_attendance(department, semester)
    
    def _run_attendance(self, department, semester):
        """Run attendance marking"""
        messagebox.showinfo(
            "Starting Attendance",
            f"Attendance for {department} {semester}\n\n"
            f"A camera window will open.\n"
            f"Press 's' to save and 'q' to quit."
        )
        
        # Recognize faces
        recognized_students, message = self.face_recognition.capture_attendance(
            department,
            semester
        )
        
        if recognized_students is None:
            messagebox.showerror("Error", message)
            return
        
        # Mark attendance
        success, msg = self.attendance_manager.mark_attendance(
            department,
            semester,
            recognized_students
        )
        
        messagebox.showinfo("Attendance Result", msg)
    
    def clear_window(self):
        """Clear window"""
        for widget in self.root.winfo_children():
            widget.destroy()


def main():
    """Main entry point"""
    root = tk.Tk()
    app = MainApplication(root)
    root.mainloop()


if __name__ == "__main__":
    main()
