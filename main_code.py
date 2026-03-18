import cv2
import time
import serial
from controller import doorAutomate   # servo control

# ================== SERIAL (ARDUINO) ==================
arduino = serial.Serial('COM5', 9600)  # change COM port

# ================== FACE RECOGNITION ==================
facedetect = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("Trainer.yml")

names = ["", "User1", "User2", "Admin"]

# ================== CAMERA ==================
video = cv2.VideoCapture(0)

# ================== FLAGS ==================
temp_access = False
temp_start = 0
temp_duration = 10

# ================== FUNCTIONS ==================

def readSensors():
    try:
        data = arduino.readline().decode().strip()
        # Expected: IR_IN,IR_OUT,ULTRA,LDR,TOUCH,RFID
        values = data.split(",")

        return {
            "entry": int(values[0]),
            "exit": int(values[1]),
            "motion": int(values[2]),
            "light": int(values[3]),
            "touch": int(values[4]),
            "rfid": values[5]
        }
    except:
        return None


def handleLED(color):
    if color == "GREEN":
        arduino.write(b'G')
    elif color == "YELLOW":
        arduino.write(b'Y')
    elif color == "RED":
        arduino.write(b'R')


def displayLCD(text):
    arduino.write((text + "\n").encode())


# ================== MAIN LOOP ==================
while True:

    sensor = readSensors()

    ret, frame = video.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = facedetect.detectMultiScale(gray, 1.3, 5)

    access_granted = False

    # ================== FACE CHECK ==================
    for (x, y, w, h) in faces:

        id, conf = recognizer.predict(gray[y:y+h, x:x+w])

        if conf < 50:
            name = names[id]
            access_granted = True
            color = (0, 255, 0)

            cv2.putText(frame, f"Authorized: {name}", (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        else:
            color = (0, 0, 255)
            cv2.putText(frame, "Unknown", (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)

    # ================== RFID CHECK ==================
    if sensor and sensor["rfid"] == "AUTHORIZED":
        access_granted = True

    # ================== SENSOR LOGIC ==================
    if sensor:

        # 🚶 Entry Detection
        if sensor["entry"] == 1:
            print("Person Entered")

        # 🚶 Exit Detection
        if sensor["exit"] == 1:
            print("Person Exited")

        # ⚠ Motion Detection
        if sensor["motion"] < 20:
            handleLED("YELLOW")
            displayLCD("Motion Detected")

        # ⚡ Flash / LDR
        if sensor["light"] < 100:
            handleLED("YELLOW")
            displayLCD("Flash Detected")

        # 🚨 Tampering
        if sensor["touch"] == 1:
            handleLED("RED")
            displayLCD("Tampering Alert!")

    # ================== ACCESS CONTROL ==================
    if access_granted:
        handleLED("GREEN")
        displayLCD("Access Granted")
        doorAutomate(1)   # OPEN

    else:
        handleLED("RED")
        displayLCD("Access Denied")
        doorAutomate(0)   # CLOSE

    # ================== DISPLAY ==================
    cv2.imshow("SMART SECURITY SYSTEM", frame)

    if cv2.waitKey(1) == 27:
        break

# ================== CLEANUP ==================
video.release()
cv2.destroyAllWindows()