# FWP 2D/main/technical_drawing/state.py
import tkinter as tk

# Görünüm
origin_x, origin_y, scale, last_pan_x, last_pan_y = 400, 300, 1.0, 0, 0
# Veri
drawn_lines, start_point_world = [], None
# Undo/Redo
history_stack, redo_stack = [[]], []
# Snap
SNAP_RADIUS = 10
snap_indicator_id, start_marker_id, snapped_point_world = None, None, None
snap_var = tk.BooleanVar(value=True)