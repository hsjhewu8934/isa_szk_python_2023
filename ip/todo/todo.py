import os

import storage
import model
import manager

def p_interfejs():
#    os.system('cls' if os.name == 'nt' else 'clear')
    print("1. Add task")
    print("2. Print all tasks")
    print("3. Mark task as done")
    print("4. Save tasks")
    print("0. Exit")

def __main__():
    print("Aplikacja TODO")
    while True:
        p_interfejs()
        akcja = input("Wybierz akcje [0-5]:")
        if akcja == "1":
            w = model.Task("A","2")
            w.print_task()
            #print(w.serialize())
            g = model.Task.from_serial("a,a,2")
            g.print_task()
            print("Add")
        elif akcja == "2":
            print("Print")
        elif akcja == "3":
            print("Mark")
        elif akcja == "4":
            print("Save")
        elif akcja == "0":
            break

__main__()

