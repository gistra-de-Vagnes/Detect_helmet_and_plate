import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
from ultralytics import YOLO

helmet_model = YOLO('helmet_best.pt')
lp_model = YOLO('lp_best.pt')

def show_image(img):
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(img_rgb)
    img_tk = ImageTk.PhotoImage(img_pil)
    panel.config(image=img_tk)
    panel.image = img_tk

def process_frame(frame):
    helmet_results = helmet_model(frame)
    lp_results = lp_model(frame)
    for result in helmet_results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = float(box.conf[0])
            label = box.cls[0]
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
            cv2.putText(frame, f"Helmet {conf:.2f}", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
    for result in lp_results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = float(box.conf[0])
            label = box.cls[0]
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255,0,0), 2)
            cv2.putText(frame, f"Plate {conf:.2f}", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,0,0), 2)
    return frame

def load_image():
    path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.png")])
    if path:
        frame = cv2.imread(path)
        frame = process_frame(frame)
        show_image(frame)

def load_video():
    path = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4 *.avi")])
    if path:
        cap = cv2.VideoCapture(path)
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frame = process_frame(frame)
            show_image(frame)
            root.update()
        cap.release()

def open_camera():
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = process_frame(frame)
        show_image(frame)
        root.update()
    cap.release()

root = tk.Tk()
root.title("Helmet & Plate Detection")

btn_img = tk.Button(root, text="Load Image", command=load_image)
btn_img.pack(side="left", padx=10, pady=10)

btn_vid = tk.Button(root, text="Load Video", command=load_video)
btn_vid.pack(side="left", padx=10, pady=10)

btn_cam = tk.Button(root, text="Open Camera", command=open_camera)
btn_cam.pack(side="left", padx=10, pady=10)

panel = tk.Label(root)
panel.pack(padx=10, pady=10)

root.mainloop()
