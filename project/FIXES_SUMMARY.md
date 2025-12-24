# Model Training Fixes - Summary

## Issues Fixed

### 1. **Missing Train Model Button**
   - **Problem**: Faculty Dashboard had no way to trigger model training
   - **Solution**: Added "Train Model" button to faculty_dashboard.py with purple color
   - **Changes**:
     - Extended window geometry from 600x500 to 800x600
     - Added `callback_train_model` parameter to FacultyDashboard constructor
     - Created new `train_model()` method to handle button click
     - Updated main.py to pass the training callback

### 2. **Missing cv2.face Import**
   - **Problem**: `cv2.face.LBPHFaceRecognizer_create()` failed - module not found
   - **Solution**: 
     - Replaced `opencv-python` with `opencv-contrib-python` (includes face recognition module)
     - Added explicit imports: `import cv2.face` in both model_training.py and face_recognition.py

### 3. **Too Strict Face Detection Parameters**
   - **Problem**: Face cascade detectMultiScale failed to find faces in 107x107 images with parameters (1.3, 5)
   - **Solution**: Changed to more sensitive parameters (1.1, 3) in both modules
   - **Files Updated**:
     - model_training.py line ~65
     - face_recognition.py line ~56

### 4. **Model Serialization Error**
   - **Problem**: Could not pickle cv2.face.LBPHFaceRecognizer object
   - **Solution**: 
     - Save recognizer as XML using `recognizer.write(model_path)` 
     - Keep label mapping as pickle file
     - Load using `recognizer.read(model_path)`
   - **File Format Changes**:
     - OLD: CSE_Sem1_model.pkl (with recognizer object inside)
     - NEW: CSE_Sem1_model.xml (recognizer) + CSE_Sem1_labels.pkl (labels)

### 5. **Semester Naming Inconsistency**
   - **Problem**: UI has "Sem 1" (with space) but file system needs "Sem1" (without space)
   - **Solution**: Normalize semester names by removing spaces in all model file checks
   - **Implementation**: `semester_normalized = semester.replace(" ", "")`
   - **Files Updated**:
     - model_training.py: train_model(), model_exists(), load_model()
     - face_recognition.py: load_model()
     - main.py: on_start_attendance()

## Files Modified

1. **src/modules/faculty_dashboard.py**
   - Added "Train Model" button
   - Extended window size
   - Added callback parameter and train_model() method

2. **src/modules/model_training.py**
   - Added `import cv2.face`
   - Fixed face detection parameters (1.1, 3)
   - Changed model saving from pickle to XML format
   - Implemented semester normalization
   - Updated load_model() to handle XML format

3. **src/modules/face_recognition.py**
   - Added `import cv2.face`
   - Fixed face detection parameters (1.1, 3)
   - Updated load_model() to handle XML + pickle format
   - Implemented semester normalization

4. **src/main.py**
   - Added training callback parameter to FacultyDashboard
   - Updated model file check to use .xml extension
   - Implemented semester normalization in on_start_attendance()

## Test Results

✅ **Model Training Test** (CSE Sem 1):
- Detected 1 face from 1 student
- Successfully created XML model file (100,149 bytes)
- Successfully created labels pickle file (26 bytes)

✅ **Model Loading Test**:
- Successfully loaded XML model
- Successfully loaded label mapping
- Recognizer object initialized and ready

## How It Works Now

1. **Faculty clicks "Train Model"** button from dashboard
2. **FacultyDashboard calls training callback** → main.py → shows training window
3. **ModelTrainingWindow appears** with progress bar
4. **Training process**:
   - Loads all student images from `data/datasets/{Dept}_{Sem}/`
   - Detects faces using Haar cascade (params: 1.1, 3)
   - Resizes faces to 200x200 pixels
   - Trains LBPH recognizer on face ROIs
5. **Saves model files**:
   - `{Dept}_{Sem}_model.xml` - LBPH recognizer (using cv2.write())
   - `{Dept}_{Sem}_labels.pkl` - student ID mapping
6. **Model ready for attendance** marking

## Key Implementation Details

### Semester Normalization
```python
semester_normalized = semester.replace(" ", "")
model_path = f"data/models/{department}_{semester_normalized}_model.xml"
```
Converts "Sem 1" → "Sem1" for consistent file naming

### Face Detection Calibration
```python
detected_faces = face_cascade.detectMultiScale(image, 1.1, 3)
```
Parameters chosen for small images (107x107 pixels typical size)

### Model Persistence
```python
# Save
self.recognizer.write(model_path)  # XML format
pickle.dump(label_dict, open(labels_path, 'wb'))

# Load
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read(model_path)
label_dict = pickle.load(open(labels_path, 'rb'))
```

## Testing Instructions

To test manually:
```python
import sys
sys.path.insert(0, 'src/modules')
from model_training import FaceModelTraining

trainer = FaceModelTraining('data')
success, msg = trainer.train_model('CSE', 'Sem 1')
print(success, msg)
```

Expected output:
```
True Model trained successfully for CSE Sem 1
Faces: X
Students: Y
```
