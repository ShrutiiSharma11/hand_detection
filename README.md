# Hand Tracking AR - Real-Time Hand Detection & Tracking

## 📋 Project Overview

**Hand Tracking AR** is a real-time hand detection and tracking application built with Python, OpenCV, and MediaPipe. The application uses your webcam to detect hands and visualize 21 hand landmarks in real-time as they move.

This is a **computer vision project focused solely on detection and tracking** — no gesture classification or machine learning prediction is involved.

## 🎯 Objective

Create a professional, simple localhost application that:
- Detects hands in real-time using MediaPipe
- Extracts and displays 21 hand landmarks
- Tracks hand movements continuously
- Provides AR-style visualization of hand structure
- Maintains clean, minimal user experience

## 🔧 How It Works

### Technology Stack

| Component | Purpose |
|-----------|---------|
| **Streamlit** | Web application framework for localhost UI |
| **Streamlit-WebRTC** | Real-time webcam streaming |
| **MediaPipe** | Hand detection & landmark extraction |
| **OpenCV** | Frame processing & drawing |
| **NumPy** | Numerical operations |
| **Python 3.8+** | Core programming language |

### Hand Tracking Pipeline

```
Webcam Input
     ↓
Frame Capture (OpenCV)
     ↓
RGB Conversion
     ↓
MediaPipe Hand Detection
     ↓
21 Landmark Extraction
     ↓
Draw Connections & Landmarks
     ↓
Real-Time Display
```

### The 21 Hand Landmarks

MediaPipe detects 21 key points on each hand:

- **0**: Wrist
- **1-4**: Thumb
- **5-8**: Index finger
- **9-12**: Middle finger
- **13-16**: Ring finger
- **17-20**: Pinky finger

## 📁 Project Structure

```
Hand_Tracking_AR/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

### app.py Components

1. **Page Configuration**: Streamlit settings and styling
2. **MediaPipe Initialization**: Hands model setup
3. **Drawing Utilities**: Landmark and connection visualization
4. **Frame Processing**: Hand detection and tracking logic
5. **Landing Page**: Initial UI with "Open Camera" button
6. **Tracking Page**: Real-time camera stream with landmarks
7. **Session Management**: State handling for camera toggle

## 🚀 Installation & Setup

### Requirements

- Python 3.8 or higher
- Windows/Mac/Linux
- Webcam
- Modern web browser (Chrome, Firefox, Edge)

### Step-by-Step Installation

#### 1. Create a Virtual Environment

```bash
python -m venv venv
```

#### 2. Activate the Virtual Environment

**Windows (Command Prompt):**
```bash
venv\Scripts\activate
```

**Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 4. Run the Application

```bash
streamlit run app.py
```

#### 5. Open in Browser

The application will automatically open in your default browser at:
```
http://localhost:8501
```

If it doesn't open automatically, manually navigate to the address above.

#### 6. Allow Webcam Permissions

When prompted by your browser, allow the application to access your webcam.

## 💻 Usage

### Starting the Application

1. Open terminal/command prompt in the project directory
2. Activate virtual environment (if not already active)
3. Run `streamlit run app.py`
4. Browser opens automatically to localhost

### Using the Hand Tracking

1. **Landing Page**: You'll see the "Hand Tracking AR" interface
2. **Click "Open Camera"**: Webcam stream loads
3. **Position Your Hand**: Place your hand in front of the camera
4. **Hand Detection**: MediaPipe detects your hand automatically
5. **Landmark Visualization**: 21 landmarks appear on your hand
6. **Move Your Hand**: Landmarks track your hand movement in real-time
7. **Click "Back"**: Return to landing page

### Landmark Visualization

- **Green Circles**: Wrist (landmark 0)
- **Red Circles**: Finger tips (landmarks 4, 8, 12, 16, 20)
- **Cyan Circles**: Other joints
- **Cyan Lines**: Connections between landmarks (bones)

## 📊 How Hand Tracking Works

### MediaPipe Hand Detection

MediaPipe uses a pre-trained deep learning model to:

1. **Detect Hand Presence**: Identifies if a hand is present in the frame
2. **Extract Region of Interest (ROI)**: Crops hand area from frame
3. **Detect Landmarks**: Locates 21 key points on the hand
4. **Calculate Confidence**: Assigns confidence scores to detections
5. **Track Hand**: Maintains consistency across frames

### Real-Time Processing

The application processes each video frame at ~30 FPS:

```
Frame → MediaPipe Detection → Landmark Extraction → Draw on Frame → Display
```

Each hand is tracked independently, supporting up to 2 simultaneous hands.

## ⚙️ Configuration

### MediaPipe Hand Model Parameters

Located in `app.py` line ~35:

```python
hands = mp_hands.Hands(
    static_image_mode=False,           # Video mode (not image)
    max_num_hands=2,                   # Detect up to 2 hands
    min_detection_confidence=0.7,      # 70% detection threshold
    min_tracking_confidence=0.5        # 50% tracking threshold
)
```

**Adjust if needed:**
- **Low FPS**: Increase `min_detection_confidence` to 0.8-0.9
- **Missed Detections**: Decrease `min_detection_confidence` to 0.5
- **Jittery Tracking**: Increase `min_tracking_confidence` to 0.7

## 🎨 Visualization Details

### Landmark Colors

| Color | Component | Landmarks |
|-------|-----------|-----------|
| 🟢 Green | Wrist | 0 |
| 🔴 Red | Finger Tips | 4, 8, 12, 16, 20 |
| 🔵 Cyan | Other Joints | 1, 2, 3, 5, 6, 7, 9, 10, 11, 13, 14, 15, 17, 18, 19 |

### Landmark Connections

Hand structure is drawn using MediaPipe's bone connections:
- Thumb: 0→1→2→3→4
- Index: 0→5→6→7→8
- Middle: 0→9→10→11→12
- Ring: 0→13→14→15→16
- Pinky: 0→17→18→19→20

## 🔍 Key Features

✅ **Real-Time Detection**: Detects hands as soon as they enter frame  
✅ **Continuous Tracking**: Landmarks follow hand movement smoothly  
✅ **Multi-Hand Support**: Detect and track up to 2 hands simultaneously  
✅ **Professional UI**: Clean, modern, dark-themed interface  
✅ **Simple Deployment**: Single Python file, runs on localhost  
✅ **No ML Training**: Uses pre-trained MediaPipe models  
✅ **Beginner-Friendly**: Well-commented, readable code  

## 📈 Performance

- **Frame Rate**: ~30 FPS on modern hardware
- **Latency**: <100ms per frame processing
- **GPU Support**: Optional CUDA acceleration available
- **CPU Only**: Runs smoothly on CPU

## 🔄 Troubleshooting

### Issue: Webcam Not Starting

**Solution:**
- Allow browser webcam permissions when prompted
- Check webcam is connected and working
- Try a different browser
- Restart the application

### Issue: Hand Not Detected

**Solution:**
- Ensure good lighting
- Position hand clearly in frame center
- Remove occlusions (objects blocking hand)
- Adjust `min_detection_confidence` in app.py (lower = more sensitive)

### Issue: Shaky/Jittery Landmarks

**Solution:**
- Improve lighting conditions
- Increase `min_tracking_confidence` value
- Move hand more slowly
- Move closer to camera

### Issue: Application Won't Run

**Solution:**
- Verify Python 3.8+ is installed: `python --version`
- Check virtual environment is activated
- Reinstall requirements: `pip install -r requirements.txt --force-reinstall`
- Clear Streamlit cache: `streamlit cache clear`

## 🚀 Deployment

### Local Network Access

To access from another device on your network:

1. Find your computer's IP address:
   - **Windows**: `ipconfig` (look for IPv4 Address)
   - **Mac/Linux**: `ifconfig` (look for inet)

2. Run Streamlit with network access:
   ```bash
   streamlit run app.py --server.address 0.0.0.0
   ```

3. Access from another device:
   ```
   http://<your-ip>:8501
   ```

## 🔮 Future Improvements

### Possible Enhancements

1. **Hand Pose Estimation**: Calculate finger angles and palm orientation
2. **Statistics Display**: Show confidence scores, frame rate, latency
3. **Recording**: Save video with tracked landmarks
4. **3D Visualization**: Render hand in 3D space
5. **Hand Signals**: Basic static hand pose recognition (not ML-based)
6. **Performance Metrics**: Display FPS and processing time
7. **Multi-Language Support**: UI in different languages
8. **Dark/Light Theme Toggle**: User preference for interface theme

### NOT Included (By Design)

❌ Gesture classification  
❌ Machine learning training  
❌ Gesture prediction  
❌ Complex animations  
❌ Multiple pages  
❌ External frameworks  

## 📚 References

- **MediaPipe**: https://mediapipe.dev/
- **OpenCV**: https://opencv.org/
- **Streamlit**: https://streamlit.io/
- **Streamlit-WebRTC**: https://github.com/whitphx/streamlit-webrtc

## 📄 License

This project is open source and available for personal and educational use.

## 👨‍💻 Author Notes

This application is designed to be:
- **Simple**: Single file, minimal dependencies
- **Professional**: Production-ready code and UI
- **Educational**: Well-commented, beginner-friendly
- **Focused**: Pure hand tracking, no unnecessary features

The emphasis is on **real-time detection and tracking** using industry-standard MediaPipe technology, not on complex ML pipelines or gesture prediction.

---

**Happy Hand Tracking! ✋**

For issues or questions, ensure you've completed all installation steps and checked the troubleshooting section above.
