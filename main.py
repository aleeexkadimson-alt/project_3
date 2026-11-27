from tkinter import *
from PIL import Image, ImageTk
from data import *
from tkinter import messagebox
from teacher import show_teacher
from student import show_student

window = Tk()
window.geometry("1920x1080")
window.resizable(False,False)
window.iconbitmap("images.ico")
window.title("Mystat")

def clear():
    for widget in window.winfo_children():
        widget.destroy()
    


def login():
    name = login_entry.get()
    password = password_entry.get()

    if name == "sama" and  password == "teacher2017":
        print("The teacher page is open")
        messagebox.showinfo("Success!","Welcome back!")
        show_teacher(window, show_register)
        return

   
    students = load_students()
    for student in students:
        if name == student["login"]:
            if password == student["password"]:
                print("The student page is open")
            messagebox.showinfo("Success",f" Welcome back {name.title()}!")
            show_student(window, student, show_register)
            return

    messagebox.showerror("Wrong vhot","ne prav login ili passwi")

def show_login():
    global entry_login, entry_password, photo
    clear()
    window.title("MyStat")
    image = Image.open("photo.jpg")
    image = image.resize((400,500))
    photo = ImageTk.PhotoImage(image)
    Label(window,image = photo).place(x=0, y=0)
    Label(window, text = "Jurnal", font=("Arial",20)).place(x=460,y=170)
    Label(window, text = "Login", font=("Arial",15)).place(x=460,y=220)
    login_entry = Entry(window, font=("Arial", 15))
    login_entry.place(x=460,y=250)
    Label(window,text="Password", font=("Arial", 15),show = "*")
    entry_password.place(x=460,y=330)
    Button(window,text="Login",font=("Arial", 15),command=login).place(x=500,y=390)




def show_register():
    global photo, login_entry, password_entry

    clear()

    image = Image.open("image.png")
    image = image.resize((1050,1080))
    photo = ImageTk.PhotoImage(image)

    foto = Label(window,image = photo)
    foto.place(x=855,y =0)











    mystat = Label(window,text= "Mystat",fg = "purple", font = ("Arial", 30 , "bold"))
    mystat.place(x=20, y = 20)

    login_label = Label(window,text= "Login",fg = "black", font = ("Arial", 20 , "bold"))
    login_label.place(x=400 ,y = 300)

    login_entry = Entry(window,fg="gray", width = 20, font=("Arial", 20,"bold"))
    login_entry.insert(0,"Login*")
    login_entry.place(x=300,y=350)
    def clear_login(window):
        if login_entry.get() == "Login*":
            login_entry.delete(0,END)
            login_entry.config(fg = "black")
    login_entry.bind("<FocusIn>", clear_login)


    password_entry = Entry(window,fg="gray", width = 20, font=("Arial", 20,"bold"), show = "*")
    password_entry.place(x=300,y=450)

    login_btn = Button(window,text = "Login",bg="purple",fg ="white", width = 10, font=("Arial", 25,"bold"), command= login)
    login_btn.place(x= 340, y = 550)














show_register()
mainloop()
