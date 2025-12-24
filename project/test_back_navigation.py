import sys
import os
import tkinter as tk

# Ensure src is importable
sys.path.insert(0, os.path.join(os.getcwd(), 'src'))

from main import MainApplication

root = tk.Tk()
root.withdraw()
app = MainApplication(root)

# Simulate faculty login
app.on_login_success('faculty1', 'Faculty')
print('After login, current_frame =', type(app.current_frame).__name__)

# Simulate pressing Back on FacultyDashboard
if hasattr(app.current_frame, 'go_back'):
    app.current_frame.go_back()
    print('Called FacultyDashboard.go_back()')
else:
    print('FacultyDashboard has no go_back()')

print('login_window exists =', app.login_window is not None)
print('current_frame now =', type(app.current_frame).__name__)

# Test ModelTraining back
app.show_model_training('CSE', 'Sem 1')
print('Now at', type(app.current_frame).__name__)
if hasattr(app.current_frame, '_go_back'):
    app.current_frame._go_back()
    print('Called ModelTrainingWindow._go_back()')
else:
    print('ModelTrainingWindow has no _go_back()')
print('current_frame now =', type(app.current_frame).__name__)

# Test StudentRegistration back
app.show_student_registration('CSE', 'Sem 1')
print('Now at', type(app.current_frame).__name__)
if hasattr(app.current_frame, '_go_back'):
    app.current_frame._go_back()
    print('Called StudentRegistrationWindow._go_back()')
else:
    print('StudentRegistrationWindow has no _go_back()')
print('current_frame now =', type(app.current_frame).__name__)

# Test StudentWindow back
app.show_student_interface()
print('Now at', type(app.current_frame).__name__)
if hasattr(app.current_frame, '_go_back'):
    app.current_frame._go_back()
    print('Called StudentWindow._go_back()')
else:
    print('StudentWindow has no _go_back()')
print('current_frame now =', type(app.current_frame).__name__)

print('Headless back-navigation test completed.')
