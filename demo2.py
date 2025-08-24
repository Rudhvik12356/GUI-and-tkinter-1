from tkinter import *
from tkinter import messagebox
from tkinter.ttk import *

screen = Tk()

screen.title("Frame and Progess Bar")
screen.geometry("700x700")
screen.config(bg="cyan")

frame1 = Frame(screen, width = 500, height = 200, border= 10, relief="ridge")
frame1.place(x = 100, y = 100)

frame2 = Frame(screen, width = 500, height = 200, border=10, relief = "solid")
frame2.place(x = 100, y = 300)

progess_bar = Progressbar(frame1, orient=HORIZONTAL, length=300, mode="indeterminate")
progess_bar.pack(side=BOTTOM)

def progessButton():
    progess_bar["value"]+=5

progess_buttton = Button(frame1, text="Press", command=progessButton).pack(side=TOP)
progess_buttton1 = Button(frame2, text="Press", command=progessButton).pack(side=RIGHT)
progess_buttton2 = Button(frame2, text="Press", command=progessButton).pack(side=RIGHT)
progess_buttton3 = Button(frame2, text="Press", command=progessButton).pack(side=RIGHT)


screen.mainloop()