from detect import run
import customtkinter as ctk
import sys
import subprocess

app = ctk.CTk()
app.geometry("400x300")
app.title("YOLOv5")

camera = None

def camera_feed_detection():
    global camera
    camera = subprocess.Popen([
        sys.executable, "detect.py", "--weights", "yolov5s.pt", "--source", "0"
    ])

def stop():
    global camera
    if camera:
        camera.terminate()
        camera = None

heading = ctk.CTkLabel(app, text="YOLOv5 Object Detection").pack(pady=20)
start_camera_button = ctk.CTkButton(app, text="Start Camera", command=camera_feed_detection).pack(pady=20)
stop_camera_button = ctk.CTkButton(app, text="Stop Camera", command=stop).pack(pady=20)

app.mainloop()
