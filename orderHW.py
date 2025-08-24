from tkinter import *
from tkinter import messagebox
from tkinter.ttk import *

screen = Tk()

screen.title("Order")
screen.geometry("600x600")
screen.config(background="red")

def login():
    u = email.get()
    p = password.get()
    
    if u == "Rudhvik" and p == "Rudhvik123":
        Label(screen, text = "You have logged in", foreground = "black", background = "white").pack()
        messagebox.showinfo("Login Message", "You have submitted in succesfully")
    else:
        Label(screen, text = "Username and/or password is incorrect", foreground = "black", background = "white").pack()
        messagebox.showwarning("Error Message", "Enter Valid Credintials Again")    

Label(screen, text = "Email: ", foreground="black", background= "white", font="Arial 10 bold").place(x=100, y=100)
Label(screen, text = "Password: ", foreground="black", background= "white", font="Arial 10 bold").place(x=100, y=125)

email = Entry(screen, width=30, justify="center")
email.place(x = 150, y=100)

password = Entry(screen, width = 30, justify = "center")
password.place(x = 175, y=125)

Label(screen, text="What food would you like: Chicken sandwich, B.L.T, Veg sandwich? or None", background="white", foreground="black", font="Arial 10 bold").place(x=50, y=200)
food_spinbox = Spinbox(screen, values=("Chicken sandwich", "B.L.T", "Veg sandwich", "None"), width=40)
food_spinbox.place(x=150, y=225)

Label(screen, text="What beverage would you like: Cola, Fanta, Orange Juice, Water or None?", background="white", foreground="black", font="Arial 10 bold").place(x=50, y=275)
drink_spinbox = Spinbox(screen, values=("Cola", "Fanta", "Orange Juice", "Water", "None"), width=40)
drink_spinbox.place(x=150, y=300)

Label(screen, text="What dessert would you like: An Ice Cream, an Ice Lolly or a Chocolate Cake or None?", background="white", foreground="black", font="Arial 10 bold").place(x=50, y=375)
dessert_spinbox = Spinbox(screen, values=("Ice Cream", "Ice Lolly", "Chocolate Cake", "None"), width=40)
dessert_spinbox.place(x=150, y=400)

button = Button(screen, text="Submit", command=login)
button.place(relx = 0.5, rely = 0.8, anchor="center" )
screen.mainloop()

screen.mainloop()