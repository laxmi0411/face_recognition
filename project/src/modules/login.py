import tkinter as tk
from tkinter import messagebox
import json
import os

class LoginSystem:
    """Phase 1: Frontend Login System"""
    
    def __init__(self, parent=None):
        self.parent = parent
        self.users_file = "users.json"
        self.current_user = None
        self.current_role = None
        self.init_users()
    
    def init_users(self):
        """Initialize default users"""
        if not os.path.exists(self.users_file):
            default_users = {
                "faculty1": {"password": "faculty123", "role": "Faculty"},
                "student1": {"password": "student123", "role": "Student"},
                "admin": {"password": "admin123", "role": "Admin"}
            }
            with open(self.users_file, 'w') as f:
                json.dump(default_users, f)
    
    def authenticate(self, username, password):
        """Authenticate user credentials"""
        try:
            with open(self.users_file, 'r') as f:
                users = json.load(f)
            
            if username in users:
                if users[username]["password"] == password:
                    self.current_user = username
                    self.current_role = users[username]["role"]
                    return True, users[username]["role"]
                else:
                    return False, "Invalid password"
            else:
                return False, "User not found"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def add_user(self, username, password, role):
        """Add new user"""
        try:
            with open(self.users_file, 'r') as f:
                users = json.load(f)
            
            if username in users:
                return False, "User already exists"
            
            users[username] = {"password": password, "role": role}
            
            with open(self.users_file, 'w') as f:
                json.dump(users, f)
            
            return True, "User added successfully"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def get_current_user(self):
        """Get current logged-in user"""
        return self.current_user
    
    def get_current_role(self):
        """Get current user role"""
        return self.current_role
    
    def logout(self):
        """Logout current user"""
        self.current_user = None
        self.current_role = None


class LoginWindow:
    """Login GUI Window"""
    
    def __init__(self, root, callback):
        self.root = root
        self.callback = callback
        self.login_system = LoginSystem()
        self.setup_window()
    
    def setup_window(self):
        """Setup login window"""
        self.root.title("Face Recognition Attendance System - Login")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # Title
        title_label = tk.Label(
            self.root, 
            text="Face Recognition Attendance System",
            font=("Arial", 14, "bold"),
            bg="lightblue",
            pady=10
        )
        title_label.pack(fill=tk.X)
        
        # Frame for login fields
        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.pack(expand=True)
        
        # Username
        tk.Label(frame, text="Username:", font=("Arial", 10)).pack(anchor="w")
        self.username_entry = tk.Entry(frame, font=("Arial", 10), width=30)
        self.username_entry.pack(pady=5)
        
        # Password
        tk.Label(frame, text="Password:", font=("Arial", 10)).pack(anchor="w")
        self.password_entry = tk.Entry(frame, font=("Arial", 10), width=30, show="*")
        self.password_entry.pack(pady=5)
        
        # Button frame
        button_frame = tk.Frame(frame)
        button_frame.pack(pady=20)
        
        # Login button
        login_btn = tk.Button(
            button_frame,
            text="Login",
            command=self.login,
            font=("Arial", 10),
            width=10,
            bg="green",
            fg="white"
        )
        login_btn.pack(side=tk.LEFT, padx=5)
        
        # Clear button
        clear_btn = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_fields,
            font=("Arial", 10),
            width=10
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Info label
        info_label = tk.Label(
            self.root,
            text="Demo Users: faculty1/faculty123 | student1/student123 | admin/admin123",
            font=("Arial", 8),
            bg="lightyellow",
            pady=5
        )
        info_label.pack(fill=tk.X, side=tk.BOTTOM)
    
    def login(self):
        """Handle login"""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return
        
        success, result = self.login_system.authenticate(username, password)
        
        if success:
            messagebox.showinfo("Success", f"Login successful as {result}")
            self.callback(self.login_system.get_current_user(), result)
        else:
            messagebox.showerror("Login Failed", result)
    
    def clear_fields(self):
        """Clear input fields"""
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.username_entry.focus()


if __name__ == "__main__":
    root = tk.Tk()
    login = LoginWindow(root, lambda u, r: print(f"Logged in as {u} with role {r}"))
    root.mainloop()
