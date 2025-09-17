# FWP 2D/main/technical_drawing/core/coordinate_systems.py
from .. import state

def screen_to_world(sx, sy):
    wx = (sx - state.origin_x) / state.scale
    wy = (sy - state.origin_y) / state.scale
    return wx, wy

def world_to_screen(wx, wy):
    sx = (wx * state.scale) + state.origin_x
    sy = (wy * state.scale) + state.origin_y
    return sx, sy