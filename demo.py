from tkinter import *
from tkinter import messagebox
from tkinter.ttk import *

screen = Tk()

screen.title("Menu")
screen.geometry("500x500")
screen.config(background = "lime")

menuBar = Menu(screen)
file = Menu(menuBar, tearoff=0)
menuBar.add_cascade(label="File", menu = file)

file.add_command(label = "New Text File", command=None)
file.add_command(label = "New File", command=None)
file.add_command(label = "New Window", command=None)
file.add_separator()
file.add_command(label = "Exit", command=screen.destroy)

edit = Menu(menuBar, tearoff=0)
menuBar.add_cascade(label="Edit", menu = edit)

edit.add_command(label = "New Text File", command=None)
edit.add_command(label = "New File", command=None)
edit.add_command(label = "New Window", command=None)
edit.add_separator()
edit.add_command(label = "Exit", command=screen.destroy)
screen.config(menu = menuBar)

selection = Menu(menuBar, tearoff=0)
menuBar.add_cascade(label="Selection", menu = selection)

selection.add_command(label = "Select All", command=None)
selection.add_command(label = "Expand Selection", command=None)
selection.add_command(label = "Shrink Selection", command=None)
selection.add_separator()
selection.add_command(label = "Exit", command=screen.destroy)
screen.config(menu = menuBar)

view = Menu(menuBar, tearoff=0)
menuBar.add_cascade(label="View", menu = view)

view.add_command(label = "Command Palette", command=None)
view.add_command(label = "Open View", command = None)
view.add_separator()
view.add_command(label = "Exit", command=screen.destroy)
screen.config(menu = menuBar)

s = Spinbox(screen, from_=2000, to = 2025)
s.place(x=200, y=20)
screen.mainloop()