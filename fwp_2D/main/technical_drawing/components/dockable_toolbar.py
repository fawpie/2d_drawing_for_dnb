# FWP 2D/main/technical_drawing/components/dockable_toolbar.py

import tkinter as tk
from tkinter import ttk

# Sınıf adının tam olarak bu şekilde yazıldığını bir kez daha kontrol edin
class DockableToolbar(ttk.Frame):
    def __init__(self, parent, canvas_widget):
        super().__init__(parent, relief=tk.RAISED, borderwidth=2)
        self.parent = parent
        self.canvas = canvas_widget
        self.docked_side = None
        self._drag_offset_x = 0
        self._drag_offset_y = 0
        self.tools = [ttk.Button(self, text=f"Tool {i+1}") for i in range(5)]
        
        self.bind("<ButtonPress-1>", self.on_drag_start)
        self.bind("<B1-Motion>", self.on_drag_motion)
        self.bind("<ButtonRelease-1>", self.on_drag_release)

    def reorient(self, side):
        """Araçların yönünü değiştirir."""
        for tool in self.tools:
            tool.pack_forget()
        
        pack_side = tk.LEFT if side in ("top", "bottom") else tk.TOP
        for tool in self.tools:
            tool.pack(side=pack_side, fill="both", expand=True, padx=2, pady=2)

    def dock(self, side):
        """Araç kutusunu belirtilen kenara sabitler."""
        self.place_forget()
        self.docked_side = side
        fill_opt = tk.X if side in ("top", "bottom") else tk.Y
        
        self.pack(side=side, fill=fill_opt, padx=2, pady=2)
        self.reorient(side)
        
        # Ana canvas'ın kalan alanı doldurmasını sağla
        self.canvas.pack_forget()
        self.canvas.pack(fill=tk.BOTH, expand=True)

    def on_drag_start(self, event):
        """Sürüklemeyi başlatır."""
        if self.docked_side:
            self.pack_forget()
            self.docked_side = None
            self.canvas.pack_forget()
            self.canvas.pack(fill=tk.BOTH, expand=True)
            
        self._drag_offset_x = event.x
        self._drag_offset_y = event.y

    def on_drag_motion(self, event):
        """Araç kutusunu fare ile hareket ettirir."""
        x = self.winfo_pointerx() - self.winfo_rootx() - self._drag_offset_x
        y = self.winfo_pointery() - self.winfo_rooty() - self._drag_offset_y
        self.place(x=x, y=y)

    def on_drag_release(self, event):
        """Sürükleme bitince docking kontrolü yapar."""
        x = self.winfo_pointerx() - self.winfo_rootx()
        y = self.winfo_pointery() - self.winfo_rooty()
        w = self.parent.winfo_width()
        h = self.parent.winfo_height()
        DOCK_SENSITIVITY = 30

        if y < DOCK_SENSITIVITY:
            self.dock("top")
        elif y > h - DOCK_SENSITIVITY:
            self.dock("bottom")
        elif x < DOCK_SENSITIVITY:
            self.dock("left")
        elif x > w - DOCK_SENSITIVITY:
            self.dock("right")