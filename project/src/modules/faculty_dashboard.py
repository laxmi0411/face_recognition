import tkinter as tk
from tkinter import messagebox, ttk


class FacultyDashboard:
    """Phase 2: Faculty Dashboard Design"""

    def __init__(self, root, username, callback_attendance_start, callback_train_model=None, callback_back=None, callback_register_students=None, callback_view_attendance=None):
        self.root = root
        self.username = username
        self.callback_attendance_start = callback_attendance_start
        self.callback_train_model = callback_train_model
        self.callback_back = callback_back
        # Optional callbacks provided by the main application
        self.callback_register_students = callback_register_students
        self.callback_view_attendance = callback_view_attendance
        self.selected_department = None
        self.selected_semester = None
        
        # Available departments and semesters
        self.departments = ["CSE", "ECE", "ME", "CE"]
        self.semesters = ["Sem 1", "Sem 2", "Sem 3", "Sem 4", "Sem 5", "Sem 6", "Sem 7", "Sem 8"]
        
        self.setup_window()
    
    def setup_window(self):
        """Setup faculty dashboard window"""
        self.root.title("Face Recognition Attendance System - Faculty Dashboard")
        self.root.geometry("800x600")
        self.root.resizable(False, False)
        
        # Header
        header = tk.Frame(self.root, bg="darkblue", pady=10)
        header.pack(fill=tk.X)
        
        welcome_label = tk.Label(
            header,
            text=f"Welcome, {self.username}",
            font=("Arial", 14, "bold"),
            fg="white",
            bg="darkblue"
        )
        welcome_label.pack()
        
        # Main frame
        main_frame = tk.Frame(self.root, padx=30, pady=30)
        main_frame.pack(expand=True)
        
        # Department selection
        tk.Label(
            main_frame,
            text="Select Department:",
            font=("Arial", 12, "bold")
        ).pack(anchor="w", pady=(10, 5))
        
        self.dept_var = tk.StringVar(value=self.departments[0])
        dept_menu = ttk.Combobox(
            main_frame,
            textvariable=self.dept_var,
            values=self.departments,
            state="readonly",
            font=("Arial", 11),
            width=30
        )
        dept_menu.pack(fill=tk.X, pady=5)
        
        # Semester selection
        tk.Label(
            main_frame,
            text="Select Semester:",
            font=("Arial", 12, "bold")
        ).pack(anchor="w", pady=(20, 5))
        
        self.sem_var = tk.StringVar(value=self.semesters[0])
        sem_menu = ttk.Combobox(
            main_frame,
            textvariable=self.sem_var,
            values=self.semesters,
            state="readonly",
            font=("Arial", 11),
            width=30
        )
        sem_menu.pack(fill=tk.X, pady=5)
        
        # Button frame
        button_frame = tk.Frame(main_frame)
        button_frame.pack(pady=20, fill=tk.X)
        
        # Start Attendance button
        start_btn = tk.Button(
            button_frame,
            text="Start Attendance",
            command=self.start_attendance,
            font=("Arial", 10, "bold"),
            bg="green",
            fg="white",
            width=15,
            height=2
        )
        start_btn.pack(side=tk.LEFT, padx=3)
        
        # Train Model button (NEW)
        train_btn = tk.Button(
            button_frame,
            text="Train Model",
            command=self.train_model,
            font=("Arial", 10, "bold"),
            bg="purple",
            fg="white",
            width=15,
            height=2
        )
        train_btn.pack(side=tk.LEFT, padx=3)
        
        # View Attendance button
        view_btn = tk.Button(
            button_frame,
            text="View Attendance",
            command=self.view_attendance,
            font=("Arial", 10, "bold"),
            bg="blue",
            fg="white",
            width=15,
            height=2
        )
        view_btn.pack(side=tk.LEFT, padx=3)
        
        # Register Students button
        register_btn = tk.Button(
            button_frame,
            text="Register Students",
            command=self.register_students,
            font=("Arial", 10, "bold"),
            bg="orange",
            fg="white",
            width=15,
            height=2
        )
        register_btn.pack(side=tk.LEFT, padx=3)
        
        # Bottom frame
        bottom_frame = tk.Frame(self.root, bg="lightgray", padx=10, pady=10)
        bottom_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        logout_btn = tk.Button(
            bottom_frame,
            text="Logout",
            command=self.logout,
            font=("Arial", 10),
            bg="red",
            fg="white"
        )
        logout_btn.pack(side=tk.RIGHT)

        # Back button: returns to previous screen (if callback provided)
        back_btn = tk.Button(
            bottom_frame,
            text="Back",
            command=self.go_back,
            font=("Arial", 10),
            bg="gray",
            fg="white"
        )
        back_btn.pack(side=tk.RIGHT, padx=(0, 10))

    def go_back(self):
        """Invoke the back callback if available"""
        if self.callback_back:
            try:
                self.callback_back()
            except Exception:
                pass
        else:
            # Fallback to logout if no callback
            self.logout()
    
    def start_attendance(self):
        """Start attendance marking"""
        self.selected_department = self.dept_var.get()
        self.selected_semester = self.sem_var.get()
        
        messagebox.showinfo(
            "Attendance Started",
            f"Starting attendance for {self.selected_department} - {self.selected_semester}\n\n"
            f"Please ensure the trained model exists for this department and semester."
        )
        
        if self.callback_attendance_start:
            self.callback_attendance_start(self.selected_department, self.selected_semester)
    
    def train_model(self):
        """Train LBPH model for selected department and semester"""
        dept = self.dept_var.get()
        sem = self.sem_var.get()
        
        if self.callback_train_model:
            self.callback_train_model(dept, sem)
        else:
            messagebox.showinfo(
                "Train Model",
                f"Training model for {dept} - {sem}\n\n"
                f"(Feature to train model will be implemented)"
            )
    
    def view_attendance(self):
        """View attendance records"""
        dept = self.dept_var.get()
        sem = self.sem_var.get()

        # If a callback is provided by the main app, use it to open the attendance file
        if self.callback_view_attendance:
            try:
                self.callback_view_attendance(dept, sem)
                return
            except Exception:
                pass

        messagebox.showinfo(
            "View Attendance",
            f"Attendance records for {dept} - {sem}\n\n"
            f"(Feature to view Excel files will be implemented)"
        )
    
    def register_students(self):
        """Register new students"""
        dept = self.dept_var.get()
        sem = self.sem_var.get()

        # If main app provided a callback to open the registration window, call it
        if self.callback_register_students:
            try:
                self.callback_register_students(dept, sem)
                return
            except Exception:
                pass

        messagebox.showinfo(
            "Register Students",
            f"Student registration for {dept} - {sem}\n\n"
            f"Navigate to Student Registration module to continue."
        )
    
    def logout(self):
        """Logout user"""
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.root.quit()


if __name__ == "__main__":
    root = tk.Tk()
    dashboard = FacultyDashboard(root, "faculty1", None, None, None, None, None)
    root.mainloop()
