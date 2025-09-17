# FWP 2D/main/artistic_drawing/app.py

import tkinter as tk
import sys

# Argümanları oku veya varsayılan değerleri kullan
try:
    project_name = sys.argv[1]
    width = int(sys.argv[2])
    height = int(sys.argv[3])
except IndexError:
    project_name = "Untitled"
    width, height = 800, 600

root = tk.Tk()
root.title(f"Artistic Drawing - {project_name}")
root.geometry(f"{width}x{height}")

canvas = tk.Canvas(root, bg="white")
canvas.pack(fill="both", expand=True)

last_x, last_y = None, None

def draw(event):
    global last_x, last_y
    if last_x and last_y:
        canvas.create_line(last_x, last_y, event.x, event.y, width=2, fill="black", capstyle=tk.ROUND, smooth=tk.TRUE)
    last_x, last_y = event.x, event.y

def reset_coords(event):
    global last_x, last_y
    last_x, last_y = None, None

canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", reset_coords)

root.mainloop()