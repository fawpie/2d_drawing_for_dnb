# FWP 2D/main/technical_drawing/components/context_menu.py

print("--- Loading context_menu.py module ---") 

import tkinter as tk
from ..core import actions
from .. import state

# YENİ TEŞHİS KODU: actions modülünün içinde ne olduğunu yazdır.
print(f"DEBUG: Contents of actions module: {dir(actions)}")

def create(root, redraw_callback):
    menu = tk.Menu(root, tearoff=0)
    
    menu.add_command(label="Undo", command=lambda: actions.undo(redraw_callback))
    menu.add_command(label="Redo", command=lambda: actions.redo(redraw_callback))
    menu.add_separator()
    menu.add_command(label="Cut", command=actions.cut)
    menu.add_command(label="Copy", command=actions.copy)
    menu.add_command(label="Paste", command=actions.paste)
    menu.add_separator()
    menu.add_checkbutton(label="Snap to Grid", variable=state.snap_var)
    
    return menu

def update_states(menu):
    menu.entryconfig("Undo", state="normal" if len(state.history_stack) > 1 else "disabled")
    menu.entryconfig("Redo", state="normal" if state.redo_stack else "disabled")