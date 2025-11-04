import sys
from manager import TaskManager

MENU = """
==========================
   MENEDŻER ZADAŃ (ToDo)
==========================
1) Dodaj zadanie
2) Pokaż wszystkie zadania
3) Pokaż tylko niewykonane
4) Oznacz jako wykonane
5) Usuń zadanie
6) Wyjście
--------------------------
Wybierz opcję (1-6): """


def prompt_nonempty(msg: str) -> str:
    while True:
        val = input(msg).strip()
        if val:
            return val
        print("Pole nie moze byc puste!")


def action_add(tm: TaskManager) -> None:
    print("\n-- Dodawanie zadania --")
    title = prompt_nonempty("Tytul: ")
    due = prompt_nonempty("Termin (np. 2015-12-31 18:00)")
    try:
        task = tm.add_task(title, due)
        print(f"Dodano {task.human_row()}")
    except ValueError as e:
        print(f"Error {e}")


def print_list(tasks) -> None:
    if not tasks:
        print("Brak zadan")
        return 
    for i, t in enumerate(tasks, 1):
        print(f"{i:>2}. {t.human_row()}")


def action_list_all(tm: TaskManager) -> None:
    print("\n-- Wszystkie zadania --")
    print_list(tm.list_tasks(include_done=True))


def action_list_open(tm: TaskManager) -> None:
    print("\n-- Niewykonane zadania --")
    print_list(tm.list_tasks(include_done=False))


def action_done(tm: TaskManager) -> None:
    print("\m--Oznacz jako wykonane --")
    task_id = prompt_nonempty("Podaj id zadania: ")
    if tm.mark_done(task_id):
        print("Zadanie oznaczone jako wykonane")
    else:
        print("Nie znaleziono zadania o podanym id")


def action_delete(tm: TaskManager):
    print("\n-- Usun zadanie --")
    task_id = prompt_nonempty("Podaj id zadania: ")
    if tm.delete_task(task_id):
        print("Zadanie usuniete")
    else:
        print("Nie znaleziono zadania")


def main():
    tm = TaskManager()

    while True:
        choice =input(MENU).strip()
        if choice == "1":
            action_add(tm)
        elif choice == "2":
            action_list_all(tm)
        elif choice == "3":
            action_list_open(tm)
        elif choice == "4":
            action_done(tm)
        elif choice == "5":
            action_delete(tm)
        elif choice == "6":
            print("Zapisano, do zobaczenia")
            break
        else:
            print("Nieprawidlowy wybor. Wpisz liczbe 1-6")

if __name__ == "__main__":
    main()

