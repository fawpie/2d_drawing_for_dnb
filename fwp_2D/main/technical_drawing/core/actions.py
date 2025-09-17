# FWP 2D/main/technical_drawing/core/actions.py

print("--- Loading actions.py module CORRECTLY ---") # TEŞHİS KODU

from .. import state
import copy

def undo(redraw_callback):
    if len(state.history_stack) > 1:
        state.redo_stack.append(state.history_stack.pop())
        state.drawn_lines = copy.deepcopy(state.history_stack[-1])
        redraw_callback()

def redo(redraw_callback):
    if state.redo_stack:
        state.history_stack.append(state.redo_stack.pop())
        state.drawn_lines = copy.deepcopy(state.history_stack[-1])
        redraw_callback()

def cut():
    print("Cut action (not implemented yet)")

def copy():
    print("Copy action (not implemented yet)")

def paste():
    print("Paste action (not implemented yet)")