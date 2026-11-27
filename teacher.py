from tkinter import *
from tkinter import messagebox
from data import load_students, save_students, sred_arif

def show_teacher(window,logout):
    students = load_students()
    entries = []

    def clear():
        for widget in window.winfo_children():
            widget.destroy()

    def save_grades():
        for student, entry in zip(students,entries):
            value = entry.get().strip()

            if value:
                try:
                    grade = int(value)
                    if grade < 1 or grade > 12:
                        messagebox.showerror("Error", "Grade must be frim 1 to 12")
                        return
                    student["grades"].append(grade)

                except ValueError:
                    messagebox.showerror("Error","Enter a number")
                    return
        save_students(students)
        messagebox.showinfo("Success","Grade saved!")
        show_list()

  


    def show_list():
        clear()
        window.title("Jurnal")
        Label(window, text = "students jurnal", font = ("Arial",22)).place(x=250,y=15)
        Button(window, text="Exit", command = logout).place(x=700,y=20)
        Label(window, text ="Student").place(x=70,y=75)
        Label(window, text = "ball 1-12").place(x=300,y=75)
        Label(window, text = "Average ball").place(x=490,y=75)
        Button(window, text="Save grades", command=save_grades).place(x=300,y=600) 
        entries.clear()
        Label(window, text="New student").place(x=70,y=430)
        new_entry = Entry(window, width = 20)
        new_entry.place(x= 170, y= 430)
       
        


        def delete_student():
            name = delete_entry.get().strip()
            for student in students:
                if student["name"].lower() == name.lower():
                    students.remove(student)
                    save_students(students)
                    show_list()
                    return
            messagebox.showerror("Error", "Student not found")

        Label(window, text="Student name:").place(x=70,y=480)
        delete_entry = Entry(window,width = 20)
        delete_entry.place(x=170,y=480)

        Button(window,text= "Delete", command=delete_student).place(x=350,y=480)

        def add_student():
            name = new_entry.get().strip()
            if not name:
                messagebox.showerror("Error","Please, enter student name")
                return
            new_student = {
                 "name":name,
                 "grades":[]
                 }
            students.append(new_student)
            save_students(students)
            messagebox.showinfo("Success","Student added!")
            show_list()
        Button(window,text="Add",command=add_student).place(x=350,y=430)

        



        

        for i, student in enumerate(students):
            y = 110 + i * 60

            Button(window, text = student["name"], font = ("Arial", 12)).place(x=70, y=y)
            entry = Entry(window, width=12, font = ("Arial",12))
            entry.place(x=300, y=y)
            entries.append(entry)

            Label(window,text=sred_arif(student["grades"]), font=("Arial",12)).place(x=490,y=y)
         

    show_list()






    