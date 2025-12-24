"""
Face Recognition Attendance System - Setup and Testing Script
This script provides step-by-step setup and testing instructions
"""

import os
import sys
import json
import subprocess
from pathlib import Path


def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)


def print_section(text):
    """Print formatted section"""
    print(f"\n► {text}")
    print("-" * 70)


def check_python_version():
    """Check Python version"""
    print_section("Step 1: Checking Python Version")
    
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7+ is required!")
        return False
    
    print("✅ Python version is compatible")
    return True


def check_dependencies():
    """Check if required packages are installed"""
    print_section("Step 2: Checking Dependencies")
    
    required_packages = {
        'cv2': 'opencv-python',
        'numpy': 'numpy',
        'openpyxl': 'openpyxl'
    }
    
    missing = []
    
    for module, package in required_packages.items():
        try:
            __import__(module)
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is NOT installed")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("\nTo install run:")
        print("pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies are installed")
    return True


def check_directory_structure():
    """Check if directory structure exists"""
    print_section("Step 3: Checking Directory Structure")
    
    required_dirs = [
        'data',
        'data/datasets',
        'data/models',
        'data/attendance',
        'src',
        'src/modules'
    ]
    
    missing = []
    
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ {dir_path}/ exists")
        else:
            print(f"❌ {dir_path}/ is missing")
            missing.append(dir_path)
    
    if missing:
        print(f"\n⚠️  Creating missing directories...")
        for dir_path in missing:
            os.makedirs(dir_path, exist_ok=True)
            print(f"   ✓ Created {dir_path}/")
    
    print("\n✅ Directory structure is complete")
    return True


def check_users_file():
    """Check if users.json exists"""
    print_section("Step 4: Checking User Credentials")
    
    if os.path.exists('users.json'):
        try:
            with open('users.json', 'r') as f:
                users = json.load(f)
            print(f"✅ users.json exists with {len(users)} users")
            
            print("\nAvailable test users:")
            for username, user_data in users.items():
                print(f"  • {username} ({user_data['role']})")
            
            return True
        except Exception as e:
            print(f"❌ Error reading users.json: {e}")
            return False
    else:
        print("⚠️  users.json not found")
        return False


def test_camera():
    """Test webcam"""
    print_section("Step 5: Testing Webcam")
    
    try:
        import cv2
        print("Testing camera access...")
        
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            cap.release()
            
            if ret:
                print("✅ Webcam is working and accessible")
                return True
            else:
                print("❌ Webcam found but unable to capture frame")
                return False
        else:
            print("❌ Webcam not found or not accessible")
            print("\nTroubleshooting:")
            print("  • Check if webcam is connected")
            print("  • Try restarting the application")
            print("  • Check camera permissions in system settings")
            return False
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def check_modules():
    """Check if all Python modules are present"""
    print_section("Step 6: Checking Python Modules")
    
    required_modules = [
        'login.py',
        'faculty_dashboard.py',
        'student_registration.py',
        'model_training.py',
        'face_recognition.py',
        'attendance_manager.py',
        'student_interface.py'
    ]
    
    missing = []
    
    for module in required_modules:
        module_path = f'src/modules/{module}'
        if os.path.exists(module_path):
            print(f"✅ {module}")
        else:
            print(f"❌ {module} is missing")
            missing.append(module)
    
    if missing:
        print(f"\n❌ Missing modules: {', '.join(missing)}")
        return False
    
    print("\n✅ All modules are present")
    return True


def run_diagnostics():
    """Run all diagnostic checks"""
    print_header("FACE RECOGNITION SYSTEM - SETUP DIAGNOSTICS")
    
    checks = [
        check_python_version,
        check_dependencies,
        check_directory_structure,
        check_users_file,
        check_modules,
        test_camera
    ]
    
    results = {}
    for check in checks:
        try:
            results[check.__name__] = check()
        except Exception as e:
            print(f"\n❌ Error in {check.__name__}: {e}")
            results[check.__name__] = False
    
    # Summary
    print_header("DIAGNOSTIC SUMMARY")
    
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    print(f"\n✅ Passed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 All checks passed! System is ready to use.")
        print("\nTo start the application, run:")
        print("  python src/main.py")
        return True
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        return False


def print_usage_guide():
    """Print usage guide"""
    print_header("QUICK START GUIDE")
    
    print("""
1. FIRST TIME SETUP:
   python setup_and_test.py    # Run all diagnostics
   python src/main.py          # Start the application

2. LOGIN AS FACULTY:
   Username: faculty1
   Password: faculty123
   
3. REGISTER STUDENTS:
   • Select Department & Semester
   • Click "Register Students"
   • Enter Student ID and Name
   • Capture face images (20 recommended)
   
4. TRAIN MODEL:
   • After registering students
   • Click "Start Training"
   • Wait for completion
   
5. MARK ATTENDANCE:
   • Click "Start Attendance"
   • Camera window opens
   • Recognized students marked automatically
   • Check Excel: data/attendance/

6. LOGIN AS STUDENT:
   Username: student1
   Password: student123
   • Click "Check Camera"
   • Click "Start Recognition"
   • Attendance will be marked

FILES & LOCATIONS:
   • Student faces:   data/datasets/{Dept}_{Sem}/{ID}_{Name}/
   • Trained models:  data/models/{Dept}_{Sem}_model.pkl
   • Attendance:      data/attendance/{Dept}_{Sem}_attendance.xlsx
   • User info:       student_info.json
   • Users:           users.json
""")


def main():
    """Main function"""
    print_header("FACE RECOGNITION ATTENDANCE SYSTEM")
    print("Version 1.0.0 - Setup & Testing Script")
    
    # Check if we're in the right directory
    if not os.path.exists('src/main.py'):
        print("\n❌ Error: Please run this script from the project root directory")
        print("(The directory containing 'src' and 'data' folders)")
        return False
    
    # Run diagnostics
    if run_diagnostics():
        print_usage_guide()
        return True
    else:
        return False


if __name__ == "__main__":
    success = main()
    
    print("\n" + "="*70)
    if success:
        print("✅ System is ready! Type: python src/main.py")
    else:
        print("❌ Please fix the issues above before running the system")
    print("="*70 + "\n")
    
    sys.exit(0 if success else 1)
