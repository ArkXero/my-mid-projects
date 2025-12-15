import cv2
import mediapipe as mp
import numpy as np
import math

# Initialize MediaPipe
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.3,  # Lowered from 0.5 for better detection
    min_tracking_confidence=0.3     # Lowered from 0.5 for better detection
)
mp_draw = mp.solutions.drawing_utils

# Create sample images for each case
def create_sample_images():
    # Create three different colored images to represent each case
    img1 = np.zeros((400, 400, 3), dtype=np.uint8)
    img1[:] = [0, 255, 0]  # Green - mouth closed
    
    img2 = np.zeros((400, 400, 3), dtype=np.uint8)
    img2[:] = [0, 0, 255]  # Red - mouth open
    
    img3 = np.zeros((400, 400, 3), dtype=np.uint8)
    img3[:] = [255, 0, 0]  # Blue - head lifted
    
    # Add text to each image
    cv2.putText(img1, "MOUTH CLOSED", (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.putText(img2, "MOUTH OPEN", (80, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.putText(img3, "HEAD LIFTED", (80, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    return img1, img2, img3

def calculate_mouth_aspect_ratio(landmarks):
    """Calculate mouth aspect ratio to detect if mouth is open or closed"""
    # More accurate mouth landmarks for MediaPipe face mesh
    # Upper lip center: 13
    # Lower lip center: 14
    # Left corner: 61
    # Right corner: 291
    
    # Get mouth landmarks
    upper_lip_center = landmarks[13]
    lower_lip_center = landmarks[14]
    left_corner = landmarks[61]
    right_corner = landmarks[291]
    
    # Calculate distances
    vertical_distance = np.linalg.norm(upper_lip_center - lower_lip_center)  # Vertical distance
    horizontal_distance = np.linalg.norm(left_corner - right_corner)  # Horizontal distance
    
    # Calculate aspect ratio
    if horizontal_distance > 0:
        mar = vertical_distance / horizontal_distance
    else:
        mar = 0
    return mar

def calculate_head_tilt(landmarks):
    """Calculate head tilt angle to detect if head is lifted"""
    # Use forehead and chin for more sensitive head lift detection
    # Forehead: 10
    # Chin: 152
    # Left eye: 33
    # Right eye: 362
    
    forehead = landmarks[10]
    chin = landmarks[152]
    left_eye = landmarks[33]
    right_eye = landmarks[362]
    
    # Calculate the vertical distance between forehead and chin
    # When head is lifted UP, this distance increases
    # When head is down, this distance decreases
    vertical_distance = chin[1] - forehead[1]
    
    # Calculate horizontal distance between eyes for normalization
    eye_distance = abs(right_eye[0] - left_eye[0])
    
    # Calculate head lift based on vertical face length
    if eye_distance > 0:
        # Normalize by eye distance
        face_length_ratio = vertical_distance / eye_distance
        # Convert to angle - positive when head is lifted
        head_angle = (face_length_ratio - 1.0) * 20  # Reduced scale factor for less sensitivity
    else:
        head_angle = 0
    
    return head_angle

def detect_face_state(landmarks):
    """Detect the current face state based on landmarks"""
    mar = calculate_mouth_aspect_ratio(landmarks)
    head_angle = calculate_head_tilt(landmarks)
    
    # Adjusted thresholds for better detection
    mouth_open_threshold = 0.015  # Lowered for more sensitive mouth detection
    head_lifted_threshold = 5  # Threshold for head lift detection (positive values = head lifted UP)
    
    # Debug output (you can comment this out later)
    print(f"MAR: {mar:.4f}, Head Angle: {head_angle:.2f}°")
    
    # Check head lift first (higher priority)
    if head_angle > head_lifted_threshold:
        return "head_lifted"
    elif mar > mouth_open_threshold:
        return "mouth_open"
    else:
        return "mouth_closed"

# Create sample images
img_mouth_closed, img_mouth_open, img_head_lifted = create_sample_images()

# Initialize camera
cap = cv2.VideoCapture(0)

# State tracking
current_state = "mouth_closed"
state_counter = 0
state_threshold = 3  # Number of consecutive frames to confirm state change (reduced for more responsiveness)

print("CV Face Detection Started!")
print("Press 'ESC' to exit")
print("Detection cases:")
print("1. Green - Mouth Closed")
print("2. Red - Mouth Open") 
print("3. Blue - Head Lifted")

while True:
    success, frame = cap.read()
    if not success:
        print("ERROR: Failed to read from camera!")
        break

    # Flip frame horizontally for mirror effect
    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape

    # Add camera info for debugging
    cv2.putText(frame, f"Camera: {w}x{h}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    # Convert to RGB for MediaPipe
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

    if result.multi_face_landmarks:
        for faceLms in result.multi_face_landmarks:
            # Convert landmarks to numpy array
            landmarks = np.array([[lm.x * w, lm.y * h] for lm in faceLms.landmark])
            
            # Detect current state
            detected_state = detect_face_state(landmarks)
            
            # State confirmation (to avoid flickering)
            if detected_state == current_state:
                state_counter = 0
            else:
                state_counter += 1
                if state_counter >= state_threshold:
                    current_state = detected_state
                    state_counter = 0
            
            # Draw face mesh (optional, comment out if you don't want to see it)
            mp_draw.draw_landmarks(frame, faceLms, mp_face_mesh.FACEMESH_TESSELATION)
            
            # Display corresponding image based on state
            if current_state == "mouth_closed":
                # Resize and place the mouth closed image
                img_resized = cv2.resize(img_mouth_closed, (200, 200))
                frame[50:250, 50:250] = img_resized
                cv2.putText(frame, "State: MOUTH CLOSED", (w-300, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                
            elif current_state == "mouth_open":
                # Resize and place the mouth open image
                img_resized = cv2.resize(img_mouth_open, (200, 200))
                frame[50:250, 50:250] = img_resized
                cv2.putText(frame, "State: MOUTH OPEN", (w-300, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                
            elif current_state == "head_lifted":
                # Resize and place the head lifted image
                img_resized = cv2.resize(img_head_lifted, (200, 200))
                frame[50:250, 50:250] = img_resized
                cv2.putText(frame, "State: HEAD LIFTED", (w-300, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
    
    else:
        # No face detected
        cv2.putText(frame, "No Face Detected", (w//2-100, h//2), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # Display the frame
    cv2.imshow("CV Face Detection", frame)
    
    # Exit on ESC key
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
