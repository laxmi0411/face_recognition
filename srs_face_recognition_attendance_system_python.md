# Software Requirements Specification (SRS)

## Role-Based Face Recognition Attendance System using Python & AI

---

## 1. Introduction

### 1.1 Purpose

This document defines the Software Requirements Specification (SRS) for a **Role-Based Face Recognition Attendance System**. The system includes **Faculty and Student roles**, a **frontend interface**, and **AI-based face recognition**, developed in **phases**. Attendance is automatically stored in **Excel files without using any database**.

This SRS is designed so that each phase can be completed independently before starting the next phase.

---

### 1.2 Scope

The system will:

* Provide a frontend interface (Login, Dashboard)
* Allow faculty to select department & semester
* Automatically recognize student faces using AI
* Store attendance department & semester-wise in Excel
* Work fully offline without any database

---

### 1.3 Definitions & Abbreviations

* **AI** – Artificial Intelligence
* **CV** – Computer Vision
* **SRS** – Software Requirements Specification
* **GUI** – Graphical User Interface

---

## 2. Overall Description

### 2.1 Product Perspective

This is a standalone desktop-based application built using Python. It uses a frontend GUI for interaction and AI modules for face recognition. Data is managed using folders and Excel files instead of a database.

---

### 2.2 User Roles

| Role    | Description                                       |
| ------- | ------------------------------------------------- |
| Faculty | Manages attendance, selects department & semester |
| Student | Gets attendance marked automatically              |

---

### 2.3 Operating Environment

* OS: Windows / Linux
* Language: Python 3.x
* Frontend: Tkinter (or PyQt)
* Libraries: OpenCV, NumPy, Pandas, OpenPyXL
* Hardware: Webcam

---

## 3. System Architecture (High Level)

Frontend (GUI)
↓
Role Validation Module
↓
AI Face Recognition Engine
↓
Attendance Manager
↓
Excel Storage System

---

## 4. Phase-wise System Design

---

## Phase 1: Frontend Login System

### 4.1 Description

This phase focuses on building the frontend login page to identify user roles.

### 4.2 Functional Requirements

* Display login screen
* Accept username and password
* Identify role (Faculty / Student)
* Redirect user to appropriate dashboard

### 4.3 Inputs

* Username
* Password

### 4.4 Outputs

* Faculty Dashboard
* Student Screen

---

## Phase 2: Faculty Dashboard Design

### 4.5 Description

This phase builds the faculty dashboard for attendance management.

### 4.6 Functional Requirements

* Select Department
* Select Semester
* Start Attendance button
* View Attendance option

### 4.7 Outputs

* Selected department & semester context

---

## Phase 3: Student Registration & Dataset Creation (AI Phase 1)

### 4.8 Description

This phase captures student facial data and organizes it department & semester-wise.

### 4.9 Functional Requirements

* Input Student ID and Name
* Assign Department & Semester
* Capture face images via camera
* Store images in structured folders

### 4.10 Outputs

* Face dataset created successfully

---

## Phase 4: Face Model Training (AI Phase 2)

### 4.11 Description

In this phase, the system trains AI models separately for each department & semester.

### 4.12 Functional Requirements

* Read dataset images
* Train face recognition model
* Save trained model with dept-sem naming

### 4.13 Outputs

* Trained AI model files

---

## Phase 5: Real-Time Face Recognition (AI Phase 3)

### 4.14 Description

This phase performs real-time face recognition when faculty starts attendance.

### 4.15 Functional Requirements

* Load correct AI model
* Detect faces from live camera
* Recognize registered students
* Display student details on screen

---

## Phase 6: Attendance Storage in Excel (AI Phase 4)

### 4.16 Description

This phase automates attendance storage into Excel files.

### 4.17 Functional Requirements

* Create Excel file if not exists
* Store Date, Time, ID, Name, Status
* Avoid duplicate attendance per day

### 4.18 Outputs

* Department & semester-wise Excel attendance files

---

## Phase 7: Student Interface

### 4.19 Description

This phase provides a simple interface for students.

### 4.20 Functional Requirements

* Display camera screen
* Show attendance confirmation message

---

## 5. Non-Functional Requirements

### 5.1 Performance

* Recognition time < 2 seconds
* Excel write < 1 second

### 5.2 Security

* Only registered faces allowed
* Faculty-only access to dashboards

### 5.3 Usability

* Simple GUI
* Minimal user interaction

### 5.4 Reliability

* No data loss
* Stable recognition process

---

## 6. Future Enhancements

* Database integration (MySQL)
* Web-based frontend
* Mobile app support
* Cloud attendance storage

---

## 7. Conclusion

This SRS provides a complete frontend-to-backend, phase-wise design for a Role-Based Face Recognition Attendance System using Python and AI. Each phase is independent, allowing structured development and easy academic evaluation.

---

**End of Document**
