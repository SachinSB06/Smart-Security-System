import cv2
import time

video = cv2.VideoCapture(0)

facedetect = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("Trainer.yml")

# ID mapping
names = ["", "Tharunkumar", "staff", "sachin"]

temp_access = False
temp_start = 0
temp_duration = 30   # seconds

while True:

    ret, frame = video.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = facedetect.detectMultiScale(gray,1.3,5)

    for (x,y,w,h) in faces:

        id, conf = recognizer.predict(gray[y:y+h,x:x+w])

        if conf < 50 and id < len(names):

            text = "ID : " + str(id) + "  Name : " + names[id]
            color = (0,255,0)
            temp_access = False

        else:

            if temp_access:

                elapsed = int(time.time() - temp_start)
                remaining = temp_duration - elapsed

                if remaining > 0:
                    text = "TEMP ACCESS : " + str(remaining) + "s"
                    color = (255,255,0)
                else:
                    text = "NEED PERMISSION"
                    color = (0,0,255)
                    temp_access = False

            else:
                text = "UNAUTHORIZED"
                color = (0,0,255)

        cv2.rectangle(frame,(x,y),(x+w,y+h),color,2)

        cv2.putText(frame,text,(x,y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,0.8,color,2)

    cv2.imshow("Face Security System",frame)

    key = cv2.waitKey(1)

    if key == ord('t'):  # give temporary access
        temp_access = True
        temp_start = time.time()

    if key == 27:
        break

video.release()
cv2.destroyAllWindows()