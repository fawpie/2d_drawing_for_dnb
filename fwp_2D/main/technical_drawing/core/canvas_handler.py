# FWP 2D/main/technical_drawing/core/canvas_handler.py (KONTROL EDİLMİŞ VE DÜZELTİLMİŞ)

from .. import state
from . import coordinate_systems as coords
from ..components import context_menu
import math
import copy

# Sınıf tanımının tam olarak "class Handler:" şeklinde olduğundan emin olun.
class Handler:
    def __init__(self, canvas, redraw_callback):
        self.canvas = canvas
        self.redraw = redraw_callback

    def get_snap(self, sx, sy):
        if not state.snap_var.get(): return None
        wx, wy = coords.screen_to_world(sx, sy)
        grid = 50 * (2 if state.scale < 0.5 else 0.5 if state.scale > 2.0 else 1)
        swx, swy = round(wx / grid) * grid, round(wy / grid) * grid
        ssx, ssy = coords.world_to_screen(swx, swy)
        return (swx, swy) if (sx - ssx)**2 + (sy - ssy)**2 < state.SNAP_RADIUS**2 else None

    def on_motion(self, event):
        if state.snap_indicator_id: self.canvas.delete(state.snap_indicator_id)
        state.snapped_point_world = self.get_snap(event.x, event.y)
        if state.snapped_point_world:
            sx, sy = coords.world_to_screen(*state.snapped_point_world)
            state.snap_indicator_id = self.canvas.create_oval(sx-5, sy-5, sx+5, sy+5, outline='red', width=1.5)

    def on_press(self, event):
        if state.start_marker_id: self.canvas.delete(state.start_marker_id)
        state.start_point_world = state.snapped_point_world or coords.screen_to_world(event.x, event.y)
        sx, sy = coords.world_to_screen(*state.start_point_world)
        state.start_marker_id = self.canvas.create_oval(sx-4, sy-4, sx+4, sy+4, outline='black', fill='white', width=1.5)

    def on_release(self, event):
        if not state.start_point_world: return
        end_point = state.snapped_point_world or coords.screen_to_world(event.x, event.y)
        state.drawn_lines.append({'start': state.start_point_world, 'end': end_point, 'color': 'blue', 'width': 2})
        state.history_stack.append(copy.deepcopy(state.drawn_lines))
        state.redo_stack.clear()
        if state.start_marker_id: self.canvas.delete(state.start_marker_id)
        state.start_point_world = None
        self.redraw()

    def on_pan_start(self, event):
        state.last_pan_x, state.last_pan_y = event.x, event.y
        
    def on_pan(self, event):
        dx, dy = event.x - state.last_pan_x, event.y - state.last_pan_y
        state.origin_x += dx
        state.origin_y += dy
        state.last_pan_x, state.last_pan_y = event.x, event.y
        self.redraw()
        
    def on_zoom(self, event):
        wxb, wyb = coords.screen_to_world(event.x, event.y)
        factor = 1.1 if event.delta > 0 else 1/1.1
        state.scale *= factor
        sxa = (wxb * state.scale) + state.origin_x
        sya = (wyb * state.scale) + state.origin_y
        state.origin_x += event.x - sxa
        state.origin_y += event.y - sya
        self.redraw()

    def show_menu(self, event, menu):
        context_menu.update_states(menu)
        menu.post(event.x_root, event.y_root)