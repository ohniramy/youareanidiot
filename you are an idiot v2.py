import tkinter as tk
import cv2
import threading
import pygame
from PIL import Image, ImageTk
import random
import psutil
import os
import sys


def resource_path(relative_path):
    """Get absolute path to resource, works for dev and PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


audio_file = resource_path("YouAreAnIdiot.mp3")
video_file = resource_path("YouAreAnIdiot.mp4")


# Give this process high priority (Windows only)
p = psutil.Process(os.getpid())
p.nice(psutil.HIGH_PRIORITY_CLASS)

speed = 20  # initial speed — quite fast already


def play_audio(audio_path):
    pygame.mixer.init()
    pygame.mixer.music.load(audio_path)
    pygame.mixer.music.play(-1)  # loop forever


def block_close(event):
    if event.keysym == 'F4' and event.state == 0x20000:  # Alt + F4
        return "break"


def move_all_windows():
    window_width = 300
    window_height = 200
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    for window_data in windows:
        new_x = window_data['x'] + window_data['speed'] * window_data['x_direction']
        new_y = window_data['y'] + window_data['speed'] * window_data['y_direction']

        if new_x <= 0 or new_x + window_width >= screen_width:
            window_data['x_direction'] *= -1
        if new_y <= 0 or new_y + window_height >= screen_height:
            window_data['y_direction'] *= -1

        window_data['x'] = new_x
        window_data['y'] = new_y
        window_data['window'].geometry(f"{window_width}x{window_height}+{int(new_x)}+{int(new_y)}")

    root.after(200, move_all_windows)


def on_window_click(window_data):
    window_data['speed'] *= 2


def play_video(window, video_path):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Error: Could not load video.")
        return

    label = tk.Label(window)
    label.pack()

    def stream():
        ret, frame = cap.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            img = img.resize((300, 200))
            imgtk = ImageTk.PhotoImage(image=img)

            label.config(image=imgtk)
            label.image = imgtk
        else:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # loop video

        window.after(200, stream)

    stream()


def create_video_window():
    window = tk.Toplevel(root)
    window.title("You are an idiot!")
    window.geometry("300x200")
    window.resizable(False, False)
    window.attributes("-topmost", True)

    window_data = {
        'x': random.randint(0, root.winfo_screenwidth() - 300),
        'y': random.randint(0, root.winfo_screenheight() - 200),
        'x_direction': random.choice([-1, 1]),
        'y_direction': random.choice([-1, 1]),
        'speed': speed,
        'window': window
    }

    play_video(window, video_file)
    window.bind("<Button-1>", lambda e, wd=window_data: on_window_click(wd))
    window.protocol("WM_DELETE_WINDOW", lambda: None)

    windows.append(window_data)


def add_window_every_400ms():
    create_video_window()
    root.after(400, add_window_every_400ms)


def increase_speed():
    global speed
    speed += 5
    root.after(2000, increase_speed)


def play_audio_in_loop():
    play_audio(audio_file)


# ────────────────────────────────────────────────
# Main program
# ────────────────────────────────────────────────

root = tk.Tk()
root.withdraw()
root.resizable(False, False)
root.bind("<Alt-KeyPress-F4>", block_close)
root.attributes("-topmost", True)

windows = []

threading.Thread(target=play_audio_in_loop, daemon=True).start()

root.after(400, add_window_every_400ms)
root.after(2000, increase_speed)
root.after(200, move_all_windows)

root.mainloop()