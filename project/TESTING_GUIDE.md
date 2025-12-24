# Face Recognition Attendance System - Testing Guide

## Overview
This guide provides step-by-step instructions to test each phase of the Face Recognition Attendance System.

---

## ✅ PHASE 1: Frontend Login System

### Objective
Test user authentication and role-based redirection.

### Test Steps

**Test 1.1: Valid Faculty Login**
1. Run `python src/main.py`
2. Enter username: `faculty1`
3. Enter password: `faculty123`
4. Click "Login"
5. **Expected**: Login successful, redirected to Faculty Dashboard

**Test 1.2: Valid Student Login**
1. Run `python src/main.py`
2. Enter username: `student1`
3. Enter password: `student123`
4. Click "Login"
5. **Expected**: Login successful, redirected to Student Interface

**Test 1.3: Invalid Credentials**
1. Run `python src/main.py`
2. Enter username: `invalid_user`
3. Enter password: `wrong_pass`
4. Click "Login"
5. **Expected**: Error message "User not found"

**Test 1.4: Empty Fields**
1. Run `python src/main.py`
2. Leave username and password empty
3. Click "Login"
4. **Expected**: Error message "Please enter username and password"

**Test 1.5: Clear Button**
1. Enter any text in fields
2. Click "Clear"
3. **Expected**: All fields are cleared, cursor in username field

### Files Involved
- `src/modules/login.py` - Login authentication
- `users.json` - User credentials

### Status: ✅ PASS/FAIL: ___________

---

## ✅ PHASE 2: Faculty Dashboard

### Objective
Test department/semester selection and button functionality.

### Prerequisites
- Complete Phase 1 (login as faculty1)

### Test Steps

**Test 2.1: Department Selection**
1. Login as faculty1
2. Click Department dropdown
3. Select "ECE"
4. **Expected**: "ECE" is selected in dropdown

**Test 2.2: Semester Selection**
1. Click Semester dropdown
2. Select "Sem 3"
3. **Expected**: "Sem 3" is selected in dropdown

**Test 2.3: Start Attendance Button**
1. Select CSE, Sem 1
2. Click "Start Attendance"
3. **Expected**: Info dialog showing selected department and semester

**Test 2.4: View Attendance Button**
1. Click "View Attendance"
2. **Expected**: Dialog showing attendance file location

**Test 2.5: Register Students Button**
1. Click "Register Students"
2. **Expected**: Dialog confirming navigation to registration

**Test 2.6: Logout Button**
1. Click "Logout"
2. Confirm logout
3. **Expected**: Returned to login screen

### Performance Metrics
- Button response time: < 500ms
- UI rendering: Smooth

### Files Involved
- `src/modules/faculty_dashboard.py` - Faculty interface

### Status: ✅ PASS/FAIL: ___________

---

## ✅ PHASE 3: Student Registration & Dataset Creation

### Objective
Test face image capture and dataset organization.

### Prerequisites
- Complete Phase 1 & 2
- Ensure webcam is connected
- Good lighting in room

### Test Steps

**Test 3.1: Registration Window Opens**
1. Login as faculty1
2. Select "CSE, Sem 1"
3. Click "Register Students"
4. **Expected**: Registration window opens

**Test 3.2: Student ID Entry**
1. Enter Student ID: "101"
2. **Expected**: Value appears in field

**Test 3.3: Student Name Entry**
1. Enter Name: "John_Doe"
2. **Expected**: Value appears in field

**Test 3.4: Image Count Selection**
1. Change image count to "15"
2. **Expected**: Spinbox shows "15"

**Test 3.5: Start Registration**
1. Enter ID: "101", Name: "John_Doe", Images: "15"
2. Click "Start Registration"
3. **Expected**: 
   - Camera window opens
   - Face detection rectangles appear
   - Counter shows "Captured: 1/15"
   - Images auto-save

**Test 3.6: Verify Dataset Created**
1. Check: `data/datasets/CSE_Sem1/101_John_Doe/`
2. **Expected**: 15 JPG files present

**Test 3.7: Student Info File**
1. Check: `student_info.json`
2. **Expected**: Contains entry for 101_John_Doe with timestamp

### Captured Data Format
```
data/datasets/
└── CSE_Sem1/
    └── 101_John_Doe/
        ├── 101_0.jpg
        ├── 101_1.jpg
        ├── 101_2.jpg
        ... (15 total)
        └── 101_14.jpg
```

### Files Involved
- `src/modules/student_registration.py` - Face capture system
- `student_info.json` - Student information

### Status: ✅ PASS/FAIL: ___________

---

## ✅ PHASE 4: Face Model Training

### Objective
Test AI model training for face recognition.

### Prerequisites
- Complete Phase 3 (register at least 3 students)
- Have captured face images in dataset directory

### Test Steps

**Test 4.1: Training Window Opens**
1. Login as faculty1
2. Select "CSE, Sem 1"
3. Click "Start Training"
4. **Expected**: Training window appears with progress bar

**Test 4.2: Progress Bar Updates**
1. Click "Start Training"
2. **Expected**: 
   - Status shows "Training in progress..."
   - Progress bar increments
   - Student count updates

**Test 4.3: Training Completion**
1. Wait for training to complete
2. **Expected**:
   - Status shows "Model trained successfully"
   - Progress bar reaches 100%
   - No errors displayed

**Test 4.4: Model Files Created**
1. Check: `data/models/`
2. **Expected**: Files present:
   - `CSE_Sem1_model.pkl` - Trained model
   - `CSE_Sem1_labels.pkl` - Label mapping

**Test 4.5: Training Time**
1. Note start time
2. Wait for completion
3. Check elapsed time
4. **Expected**: < 5 minutes for 3-5 students

### Training Statistics
- Students: 3, Images: 20 each = 60 faces
- Expected training time: 1-2 minutes
- Model size: 1-5 MB

### Files Involved
- `src/modules/model_training.py` - Training engine
- `data/models/` - Model storage

### Status: ✅ PASS/FAIL: ___________

---

## ✅ PHASE 5: Real-Time Face Recognition

### Objective
Test live face detection and recognition.

### Prerequisites
- Complete Phase 4 (model trained)
- Good lighting
- All registered students present (optional)

### Test Steps

**Test 5.1: Camera Opens**
1. Login as faculty1
2. Select "CSE, Sem 1"
3. Click "Start Attendance"
4. **Expected**: Camera window opens with live feed

**Test 5.2: Face Detection**
1. Position face in front of camera
2. **Expected**:
   - Blue rectangles around detected faces
   - Rectangle updates in real-time

**Test 5.3: Face Recognition**
1. Stand still for 2-3 seconds
2. **Expected**:
   - Student name appears above rectangle
   - Confidence score displayed (0-100%)
   - Green box for high confidence (>70%)

**Test 5.4: Multi-Face Recognition**
1. Gather 2-3 students in frame
2. **Expected**:
   - All faces detected simultaneously
   - Each shows correct name and confidence
   - Multiple rectangles visible

**Test 5.5: Save Attendance (Press 's')**
1. Press 's' key
2. **Expected**:
   - Camera closes
   - Confirmation message appears
   - Attendance marked for all recognized students

**Test 5.6: Quit (Press 'q')**
1. Press 'q' key
2. **Expected**:
   - Camera closes
   - Returns to dashboard

### Recognition Metrics
- Detection time: ~100ms per frame
- Recognition time: ~50-100ms
- Accuracy: 85-95% with good lighting
- Minimum confidence: 60%

### Files Involved
- `src/modules/face_recognition.py` - Recognition engine

### Status: ✅ PASS/FAIL: ___________

---

## ✅ PHASE 6: Attendance Storage in Excel

### Objective
Test automatic attendance marking in Excel files.

### Prerequisites
- Complete Phase 5 (run attendance marking)

### Test Steps

**Test 6.1: Excel File Created**
1. Check: `data/attendance/CSE_Sem1_attendance.xlsx`
2. **Expected**: File exists and is valid Excel

**Test 6.2: File Contents**
1. Open Excel file in Excel/LibreOffice
2. **Expected**: 
   - Headers: Date, Time, Student ID, Student Name, Department, Status
   - Data rows for marked students
   - Proper formatting with colors

**Test 6.3: Record Format**
1. Check attendance records
2. **Expected**:
   - Date: YYYY-MM-DD format
   - Time: HH:MM:SS format
   - Student ID: Matches registration
   - Department: CSE
   - Status: "Present"

**Test 6.4: No Duplicates**
1. Run attendance twice same day
2. Check Excel file
3. **Expected**: Same student appears only once per day

**Test 6.5: Multiple Records**
1. Mark attendance for 5+ students
2. Check Excel
3. **Expected**: All records present, no data loss

### Excel File Structure
```
Date       | Time     | Student ID | Student Name | Department | Status
-----------|----------|-----------|--------------|-----------|--------
2025-12-14 | 10:30:45 | 101       | John Doe     | CSE        | Present
2025-12-14 | 10:31:20 | 102       | Jane Smith   | CSE        | Present
```

### Files Involved
- `src/modules/attendance_manager.py` - Excel management
- `data/attendance/` - Excel storage

### Status: ✅ PASS/FAIL: ___________

---

## ✅ PHASE 7: Student Interface

### Objective
Test student-friendly attendance interface.

### Test Steps

**Test 7.1: Student Login**
1. Run `python src/main.py`
2. Login with student1/student123
3. **Expected**: Student interface window opens

**Test 7.2: Camera Check Button**
1. Click "Check Camera"
2. **Expected**:
   - Status updates to "Camera: ✓ Working"
   - Success message appears

**Test 7.3: Start Recognition Button**
1. Click "Start Recognition"
2. **Expected**:
   - Status changes to "Scanning..."
   - After delay: Shows confirmation message
   - Status displays: "✓ PRESENT"

**Test 7.4: Error Handling**
1. Disconnect webcam
2. Click "Start Recognition"
3. **Expected**: Error message "Webcam not found"

**Test 7.5: Instructions Display**
1. Check displayed instructions
2. **Expected**: Clear step-by-step instructions shown

### UI Elements
- Title: "Mark Your Attendance"
- Instructions: Clear and visible
- Camera Status: Updates in real-time
- Attendance Status: Shows result
- Buttons: Check Camera, Start Recognition, Exit

### Files Involved
- `src/modules/student_interface.py` - Student UI

### Status: ✅ PASS/FAIL: ___________

---

## 🧪 END-TO-END TEST SCENARIOS

### Scenario 1: Complete Attendance Cycle
**Duration**: 10-15 minutes

1. **Faculty Setup**:
   - Login as faculty1
   - Select CSE, Sem 1
   - Register 3 new students (5 images each)
   - Train model

2. **Attendance Marking**:
   - Start Attendance
   - All 3 students stand in frame
   - Mark attendance (press 's')
   - Check Excel file

3. **Verification**:
   - All 3 records in Excel
   - Correct date/time
   - "Present" status
   - No duplicates

### Scenario 2: Multi-Department Testing
**Duration**: 20 minutes

1. Register students in:
   - CSE, Sem 1 (3 students)
   - ECE, Sem 2 (3 students)
   - ME, Sem 3 (3 students)

2. Train models for each dept/sem

3. Run attendance for each combination

4. Verify separate Excel files created

### Scenario 3: Stress Test
**Duration**: 30 minutes

1. Register 10 students in one department
2. Train model (should take 3-5 minutes)
3. Gather all 10 students
4. Start attendance
5. Verify all 10 recognized and marked

### Scenario 4: Error Handling
**Duration**: 15 minutes

1. Test missing model scenario
2. Test low lighting conditions
3. Test unregistered student in camera
4. Test Excel write permission errors
5. Verify graceful error messages

---

## 📊 Test Results Summary

| Phase | Test Name | Status | Notes |
|-------|-----------|--------|-------|
| 1 | Faculty Login | ✅/❌ | |
| 1 | Student Login | ✅/❌ | |
| 1 | Invalid Login | ✅/❌ | |
| 2 | Department Selection | ✅/❌ | |
| 2 | Dashboard Buttons | ✅/❌ | |
| 3 | Student Registration | ✅/❌ | |
| 3 | Dataset Creation | ✅/❌ | |
| 4 | Model Training | ✅/❌ | |
| 4 | Model Creation | ✅/❌ | |
| 5 | Face Detection | ✅/❌ | |
| 5 | Face Recognition | ✅/❌ | |
| 6 | Excel Creation | ✅/❌ | |
| 6 | Attendance Marking | ✅/❌ | |
| 7 | Student Interface | ✅/❌ | |

---

## 🐛 Bug Report Template

**Test Phase**: ___________
**Test Case**: ___________
**Expected Behavior**: ___________
**Actual Behavior**: ___________
**Steps to Reproduce**:
1. ___________
2. ___________
3. ___________

**Screenshot/Error Message**: ___________

**Severity**: (Critical/High/Medium/Low)

---

## ✅ System Ready!

If all tests pass, your Face Recognition Attendance System is ready for:
- ✅ Student projects
- ✅ Academic use
- ✅ Production deployment
- ✅ Further customization

---

**Test Date**: __________
**Tester Name**: __________
**Overall Status**: ✅ PASS / ❌ FAIL
