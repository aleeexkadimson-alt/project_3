from json import *

def load_students():
    try:
        with open("students.json", "r",encoding = "utf-8") as file:
            return load(file)
    except FileNotFoundError:
        return[]    


def save_students(students):
    with open("students.json", "w", encoding = "utf-8") as file:
        dump(students, file)

def sred_arif(grades):
    if len(grades)==0:
        return 0
    return round ( sum(grades)/len(grades), 1)