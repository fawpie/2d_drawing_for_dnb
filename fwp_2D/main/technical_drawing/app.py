# FWP 2D/main/technical_drawing/app.py

import tkinter as tk
from tkinter import ttk
import sys
import math

# Modülleri içe aktar
from . import state
from .components import dockable_toolbar, context_menu
from .core import canvas_handler, coordinate_systems as coords

def main():
    try: project_name = sys.argv[1]
    except IndexError: project_name = "Untitled"
    
    root = tk.Tk()
    root.title(f"Technical Drawing - {project_name}")
    root.withdraw()

    # Yükleniyor Ekranı
    loader = tk.Toplevel(root); loader.geometry("200x50"); loader.overrideredirect(True)
    x, y = root.winfo_screenwidth() // 2 - 100, root.winfo_screenheight() // 2 - 25
    loader.geometry(f"+{x}+{y}")
    ttk.Label(loader, text="Loading...", font=("Helvetica", 12)).pack(pady=15)
    loader.update()

    # Ana Arayüz Elemanları
    canvas = tk.Canvas(root, bg="white")
    
    # Yeniden çizim fonksiyonu (tüm modüller tarafından kullanılacak)
    def redraw_all():
        canvas.delete("all")
        draw_grid()
        for line in state.drawn_lines:
            sx1, sy1 = coords.world_to_screen(line['start'][0], line['start'][1])
            sx2, sy2 = coords.world_to_screen(line['end'][0], line['end'][1])
            canvas.create_line(sx1, sy1, sx2, sy2, fill=line['color'], width=line['width'])
        context_menu.update_states(c_menu)

    def draw_grid():
        w, h = canvas.winfo_width(), canvas.winfo_height()
        if w == 1: return # Pencere henüz boyutlandırılmamışsa çizim yapma
        tl_wx, tl_wy = coords.screen_to_world(0,0); br_wx, br_wy = coords.screen_to_world(w,h)
        grid = 50 * (2 if state.scale<0.5 else .5 if state.scale>2 else 1)
        # ... Grid çizim mantığı ...
        start_x = math.floor(tl_wx / grid) * grid
        for i in range(int((br_wx - start_x) / grid) + 1):
            wx = start_x + i * grid
            sx, _ = coords.world_to_screen(wx, tl_wy)
            color = '#555' if wx==0 else'#ccc'
            canvas.create_line(sx, 0, sx, h, fill=color)
        start_y = math.floor(tl_wy / grid) * grid
        for i in range(int((br_wy - start_y) / grid) + 1):
            wy = start_y + i * grid
            _, sy = coords.world_to_screen(tl_wx, wy)
            color = '#555' if wy==0 else'#ccc'
            canvas.create_line(0, sy, w, sy, fill=color)

    # Modülleri Başlat ve Birbirine Bağla
    handler = canvas_handler.Handler(canvas, redraw_all)
    toolbar = dockable_toolbar.DockableToolbar(root, canvas_widget=canvas)
    c_menu = context_menu.create(root, redraw_all)
    toolbar.dock("top")

    # Olayları Bağla
    canvas.bind("<Motion>", handler.on_motion)
    canvas.bind("<Button-1>", handler.on_press)
    canvas.bind("<ButtonRelease-1>", handler.on_release)
    canvas.bind("<ButtonPress-2>", handler.on_pan_start)
    canvas.bind("<B2-Motion>", handler.on_pan)
    canvas.bind("<MouseWheel>", handler.on_zoom)
    canvas.bind("<Button-3>", lambda e: handler.show_menu(e, c_menu))
    canvas.bind("<Configure>", lambda e: redraw_all())

    # Uygulamayı Başlat
    def launch():
        loader.destroy()
        root.geometry("800x600")
        root.deiconify()
    root.after(500, launch)
    root.mainloop()

if __name__ == "__main__":
    main()