from tkinter import *
from tkinter import messagebox
from data import sred_arif

def show_student(window,student,logout):
    for widget in window.winfo_children():
        widget.destroy()
    window.title("Student journal")
    

    Label(window, text = "Student journal",font=("Arial",22,"bold")).place(x=250,y=30)
    Label(window,text = student ["name"] ,font = ("Arial",18,"bold")).place(x=100,y=100)
    Label(window, text = "My grades:", font = ("Arial", 14)).place(x=70,y=140)
    for i, grade in enumerate(student["grades"]):
        Label(window, text = f"Grade {i + 1}: {grade}", font = ("Arial",14)).place(x=100,y=180+i*35)
    Label(window,text = f"Average: {sred_arif(student["grades"])}", font= ("Arial",16, "bold")).place(x=100,y=600)
    Button(window,text = "Exit", command = logout).place(x=500,y=30)
    


