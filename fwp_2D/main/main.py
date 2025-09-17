# FWP 2D/main/main.py (DÜZELTİLMİŞ)

import tkinter as tk
from tkinter import simpledialog, ttk
import subprocess
import sys
import os

def launch_app(script_path_rel, project_name, dimensions=None):
    """
    Belirtilen script'i bir modül olarak çalıştırır.
    Bu, göreceli (relative) importların doğru çalışmasını sağlar.
    """
    # Örnek: 'technical_drawing/app.py' -> 'main.technical_drawing.app'
    module_path = "main." + script_path_rel.replace('/', '.').replace('\\', '.').replace('.py', '')
    
    command = [sys.executable, '-m', module_path, project_name]
    
    if dimensions:
        command.extend([str(dimensions[0]), str(dimensions[1])])
    
    # Başlatıcıyı kapat ve yeni uygulamayı bağımsız bir süreç olarak başlat
    root.destroy()
    subprocess.Popen(command)

def start_artistic_project():
    name = simpledialog.askstring("Project Name", "Enter a name for your drawing:")
    if not name: return
    width = simpledialog.askinteger("Canvas Width", "Enter width:", initialvalue=800)
    height = simpledialog.askinteger("Canvas Height", "Enter height:", initialvalue=600)
    if not width or not height: return
    
    # DÜZELTME: Dosya yolunu modül olarak çalıştırılacak şekilde veriyoruz
    launch_app('artistic_drawing/app.py', name, (width, height))

def start_technical_project():
    name = simpledialog.askstring("Project Name", "Enter a name for your technical project:")
    if not name: return
    
    # DÜZELTME: Dosya yolunu modül olarak çalıştırılacak şekilde veriyoruz
    launch_app('technical_drawing/app.py', name)

# --- Launcher Arayüzü (Değişiklik yok) ---
root = tk.Tk()
root.title("Project Launcher")
root.geometry("400x200")
main_frame = ttk.Frame(root, padding="20")
main_frame.pack(fill="both", expand=True)
ttk.Label(main_frame, text="Choose your project type:", font=("Helvetica", 14)).pack(pady=10)
ttk.Button(main_frame, text="Artistic Drawing", command=start_artistic_project).pack(fill="x", pady=5)
ttk.Button(main_frame, text="Technical Drawing", command=start_technical_project).pack(fill="x", pady=5)
root.mainloop()