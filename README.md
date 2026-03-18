# Smart Security System 🔐

This project is an AI-based smart security system using:

## 🚀 Features
- Face Recognition (OpenCV LBPH)
- RFID Authentication
- Entry/Exit Detection (IR Sensors)
- Motion Detection (Ultrasonic)
- Flash Detection (LDR)
- Tampering Detection (Touch Sensor)
- LED Alerts (Green, Yellow, Red)
- LCD Display Output
- Servo Door Automation

## 🧠 Technologies Used
- Python
- OpenCV
- Arduino
- Machine Learning (LBPH)

## 📂 Project Workflow
1. Run `datacollect.py` → Collect face data  
2. Run `trainingdemo.py` → Train model  
3. Run `main_security_system.py` → Run system  

## 🔌 Hardware Used
- IR Sensors
- Ultrasonic Sensor
- LDR Sensor
- Touch Sensor
- RFID Module
- Servo Motor
- LEDs
- LCD I2C Display

## ▶️ How to Run

```bash
pip install -r requirements.txt
python main_security_system.py