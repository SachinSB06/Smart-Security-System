import cv2
import os

# Open webcam
video = cv2.VideoCapture(0)

# Check if camera opened successfully
if not video.isOpened():
    print("Error: Could not open camera")
    exit()

# Load face detection model
facedetect = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# Create dataset folder if not exists
if not os.path.exists("datasets"):
    os.makedirs("datasets")

# Ask user ID
id = input("Enter Your ID: ")

count = 0

while True:
    ret, frame = video.read()

    # If frame not captured, skip
    if not ret or frame is None:
        print("Failed to capture frame")
        continue

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = facedetect.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1

        # Save face image
        cv2.imwrite("datasets/User." + str(id) + "." + str(count) + ".jpg",
                    gray[y:y+h, x:x+w])

        # Draw rectangle around face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

    # Show camera window
    cv2.imshow("Face Dataset Collection", frame)

    # Press ESC or collect 500 images
    key = cv2.waitKey(1)
    if key == 27 or count >= 500:
        break

# Release resources
video.release()
cv2.destroyAllWindows()

print("Dataset Collection Done")