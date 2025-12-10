import sys
from sqlalchemy.orm import Session
from models import engine, ChatSession,ChatMessage
#from manager import SessionManager

MENU = """
=== AI Notes ===
1. Utwórz nową sesję
2. Lista sesji
3. Kontynuuj sesję
4. Pokaż historię sesji
5. Eksportuj sesję do pliku
6. Usun sesje
0. Wyjście
--------------------------
Wybierz opcję (1-6): """


def prompt_nonempty(msg: str) -> str:
    while True:
        val = input(msg).strip()
        if val:
            return val
        print("Pole nie moze byc puste!")

def print_sessions_list(tasks) -> None:
    if not tasks:
        print("Brak zadan")
        return
#    for i, t in enumerate(tasks, 1):
#        print(f"{i:>2}. {t.human_row()}")


def action_new_session(sm) -> None:
    print("\n-- Tworzenie nowej sesji --")
    session_name = prompt_nonempty(": ")
 
def action_print_sessions_lists(sm) -> None:
    pass

def action_continue_session(sm) -> None:
    pass

def action_print_session_history(sm) -> None:
    pass

def action_save_session_history(sm) -> None:
    pass

def action_delete_session(sm) -> None:
    pass


def main():
    sm = None

    while True:
        choice =input(MENU).strip()
        if choice == "1":
            action_new_session(sm)
        elif choice == "2":
            action_print_sessions_lists(sm)
        elif choice == "3":
            action_continue_session(sm)
        elif choice == "4":
            action_print_session_history(sm)
        elif choice == "5":
            action_save_session_history(sm)           
        elif choice == "6":
            print("Zapisano, do zobaczenia")
            action_delete_session(sm)
        elif choice == "0":
            print("do zobaczenia")
            break
        else:
            print("Nieprawidlowy wybor. Wpisz liczbe 1-6")

if __name__ == "__main__":
    main()

