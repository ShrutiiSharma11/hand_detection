import streamlit as st
import cv2
import mediapipe as mp
import numpy as np
from streamlit_webrtc import webrtc_streamer, WebRtcMode
import av

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Hand Tracking AR",
    page_icon="✋",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Hide the default sidebar and footer
hide_streamlit_style = """
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stApp { background-color: #0a0a0a; }
</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# ==================================================
# MEDIAPIPE INITIALIZATION
# ==================================================

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)

# ==================================================
# CUSTOM DRAWING UTILITIES
# ==================================================

def draw_landmarks(frame, hand_landmarks, handedness):
    """
    Draw hand landmarks and connections on the frame.
    
    Parameters:
    - frame: The video frame
    - hand_landmarks: MediaPipe hand landmarks
    - handedness: Left or Right hand
    """
    h, w, c = frame.shape
    
    # Extract landmark coordinates
    landmarks = hand_landmarks.landmark
    
    # Draw connections (bones)
    connections = [
        # Thumb
        (0, 1), (1, 2), (2, 3), (3, 4),
        # Index finger
        (0, 5), (5, 6), (6, 7), (7, 8),
        # Middle finger
        (0, 9), (9, 10), (10, 11), (11, 12),
        # Ring finger
        (0, 13), (13, 14), (14, 15), (15, 16),
        # Pinky
        (0, 17), (17, 18), (18, 19), (19, 20)
    ]
    
    # Draw connections with cyan color
    for connection in connections:
        start_idx, end_idx = connection
        start = landmarks[start_idx]
        end = landmarks[end_idx]
        
        # Convert to pixel coordinates
        start_pos = (int(start.x * w), int(start.y * h))
        end_pos = (int(end.x * w), int(end.y * h))
        
        cv2.line(frame, start_pos, end_pos, (0, 255, 255), 2)
    
    # Draw landmarks (joints) as circles
    for idx, landmark in enumerate(landmarks):
        x = int(landmark.x * w)
        y = int(landmark.y * h)
        
        # Wrist (landmark 0) - green
        if idx == 0:
            cv2.circle(frame, (x, y), 6, (0, 255, 0), -1)
        # Finger tips - red
        elif idx in [4, 8, 12, 16, 20]:
            cv2.circle(frame, (x, y), 6, (0, 0, 255), -1)
        # Other joints - cyan
        else:
            cv2.circle(frame, (x, y), 5, (0, 255, 255), -1)
    
    # Display handedness label
    label = f"{handedness} Hand"
    cv2.putText(frame, label, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, (0, 255, 0), 2)
    
    return frame

def process_frame(frame):
    """
    Process a single frame for hand detection and tracking.
    
    Parameters:
    - frame: Input video frame
    
    Returns:
    - Processed frame with hand landmarks drawn
    """
    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Detect hands
    results = hands.process(rgb_frame)
    
    # Draw landmarks if hands are detected
    if results.multi_hand_landmarks and results.multi_handedness:
        for hand_landmarks, handedness_info in zip(
            results.multi_hand_landmarks, 
            results.multi_handedness
        ):
            handedness = handedness_info.classification[0].label
            frame = draw_landmarks(frame, hand_landmarks, handedness)
    else:
        # Display "No hand detected" message
        cv2.putText(frame, "No hand detected", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (100, 100, 100), 2)
    
    return frame

# ==================================================
# STREAMLIT INTERFACE
# ==================================================

def landing_page():
    """Display the initial landing page"""
    # Custom CSS for centering and styling
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <style>
            .main-title {
                text-align: center;
                font-size: 3.5rem;
                font-weight: 900;
                margin-bottom: 0.2rem;
                background: linear-gradient(135deg, #00d4ff, #00ff88);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
            }
            .subtitle {
                text-align: center;
                font-size: 1.3rem;
                color: #888888;
                margin-bottom: 2rem;
                font-weight: 300;
            }
            .description {
                text-align: center;
                font-size: 1rem;
                color: #999999;
                margin-top: 1rem;
                font-weight: 300;
            }
        </style>
        """, unsafe_allow_html=True)
        
        st.markdown('<div class="main-title">✋ HAND TRACKING AR</div>', 
                   unsafe_allow_html=True)
        st.markdown("""
        <div class="subtitle">
            Real-Time Hand Detection<br>& Tracking
        </div>
        """, unsafe_allow_html=True)
        
        # Button to open camera
        st.markdown("<br>", unsafe_allow_html=True)
        camera_button = st.button("📷 Open Camera", use_container_width=True, 
                                 key="open_camera")
        
        st.markdown("""
        <div class="description">
            Start your camera to begin<br>hand tracking
        </div>
        """, unsafe_allow_html=True)
        
        return camera_button

def get_rtc_configuration():
    """Build ICE servers: Google STUN always, plus TURN from st.secrets when configured"""
    ice_servers = [{"urls": ["stun:stun.l.google.com:19302"]}]

    try:
        turn = st.secrets["turn"]
        ice_servers.append({
            "urls": list(turn["urls"]),
            "username": turn["username"],
            "credential": turn["credential"],
        })
    except Exception:
        # No secrets locally: STUN alone is enough on localhost
        pass

    return {"iceServers": ice_servers}

def tracking_page():
    """Display the hand tracking interface"""
    st.markdown("""
    <style>
        .tracking-title {
            text-align: center;
            font-size: 2.5rem;
            font-weight: 900;
            margin-bottom: 1rem;
            background: linear-gradient(135deg, #00d4ff, #00ff88);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="tracking-title">✋ HAND TRACKING AR</div>', 
               unsafe_allow_html=True)
    
    st.markdown("### Real-Time Hand Detection")
    
    # WebRTC configuration
    rtc_configuration = get_rtc_configuration()

    class VideoProcessor:
        def recv(self, frame):
            img = frame.to_ndarray(format="bgr24")
            
            # Process the frame
            img = process_frame(img)
            
            return av.VideoFrame.from_ndarray(img, format="bgr24")
    
    webrtc_ctx = webrtc_streamer(
        key="hand-tracking",
        mode=WebRtcMode.SENDRECV,
        rtc_configuration=rtc_configuration,
        video_processor_factory=VideoProcessor,
        media_stream_constraints={"video": True, "audio": False},
        async_processing=True,
    )
    
    # Display instructions
    st.markdown("""
    <div style="text-align: center; color: #888; font-size: 0.95rem; margin-top: 1rem;">
        💡 Place your hand in front of the camera<br>
        The system will detect and track your hand landmarks in real-time
    </div>
    """, unsafe_allow_html=True)
    
    return webrtc_ctx

# ==================================================
# MAIN APPLICATION FLOW
# ==================================================

# Initialize session state
if "camera_open" not in st.session_state:
    st.session_state.camera_open = False

# Landing page
if not st.session_state.camera_open:
    camera_clicked = landing_page()
    
    if camera_clicked:
        st.session_state.camera_open = True
        st.rerun()
else:
    # Tracking page
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        tracking_page()
    
    # Back button
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button("🔙 Back", use_container_width=True, key="back_button"):
            st.session_state.camera_open = False
            st.rerun()

# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div style="text-align: center; color: #555; font-size: 0.85rem; margin-top: 2rem;">
    Powered by MediaPipe | OpenCV | Streamlit
</div>
""", unsafe_allow_html=True)
