# import tkinter for GUI
import tkinter as tk
from tkinter import ttk
import game
import display

# meta
root = tk.Tk()
root.title("Golden Py")

# window frame init
mainframe = ttk.Frame(root, padding=(3, 3, 12, 12))

# put frame in GUI
mainframe.grid(column = 0, row = 0, sticky = (tk.N, tk.W, tk.E, tk.S))


# call build ui from display.py
display.build_ui(mainframe)


# start event loop - needed to make things appear and be interactable
root.mainloop()
