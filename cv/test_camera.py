import cv2

print("Testing camera access...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Cannot open camera!")
    print("Trying camera index 1...")
    cap = cv2.VideoCapture(1)
    if not cap.isOpened():
        print("ERROR: Cannot open camera 1 either!")
        exit()

print("Camera opened successfully!")

# Try to read a frame
ret, frame = cap.read()
if ret:
    print(f"Frame captured successfully! Shape: {frame.shape}")
    print(f"Frame is not black: {frame.mean() > 0}")
else:
    print("ERROR: Cannot read from camera!")

cap.release()
print("\nIf you see this, the camera hardware is working.")
print("The issue might be:")
print("1. macOS camera permissions - Go to System Settings > Privacy & Security > Camera")
print("2. Lighting is too dark")
print("3. Face not visible to camera")
