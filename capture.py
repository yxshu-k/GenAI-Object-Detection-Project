import cv2
import sys

try:
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        sys.exit(1)
    
    print("Press SPACE to capture image...")
    captured = False
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break
        
        cv2.imshow("Camera", frame)
        key = cv2.waitKey(1)
        
        if key % 256 == 32:  # SPACE key
            img_name = "sample.jpg"
            cv2.imwrite(img_name, frame)
            print(f"✓ {img_name} saved successfully!")
            captured = True
            break
        elif key % 256 == 27:  # ESC key
            print("Escape hit, closing...")
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    if captured:
        print("✓ Image capture completed successfully!")
    else:
        sys.exit(1)
        
except Exception as e:
    print(f"✗ Error during image capture: {str(e)}")
    sys.exit(1)