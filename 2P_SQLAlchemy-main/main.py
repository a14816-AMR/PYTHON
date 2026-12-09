from datetime import datetime
from models import Task, User
from resources_tasks import register_task, list_tasks, edit_task, delete_task
from resources_users import register_user, list_users, edit_user, delete_user


def read_date():
    text = input("Start date (YYYY-MM-DD HH:MM): ")
    return datetime.strptime(text, "%Y-%m-%d %H:%M")


def menu_users():
    while True:
        print("\n--- USERS ---")
        print("1 - Create | 2 - List | 3 - Edit | 4 - Delete | 0 - Back")
        op = input("Option: ")

        if op == "1":
            username = input("Username: ")
            position = input("Position: ")
            register_user(User(username, position))
        elif op == "2":
            for u in list_users():
                print(u)
        elif op == "3":
            id = int(input("User ID: "))
            username = input("New username: ")
            position = input("New position: ")
            active = input("Active (y/n): ") == "y"
            admin = input("Admin (y/n): ") == "y"
            edit_user(id, username, position, active, admin)
        elif op == "4":
            delete_user(int(input("User ID: ")))
        elif op == "0":
            break


def menu_tasks():
    while True:
        print("\n--- TASKS ---")
        print("1 - Create | 2 - List | 3 - Edit | 4 - Delete | 0 - Back")
        op = input("Option: ")

        if op == "1":
            task = input("Task: ")
            duration = int(input("Duration (min): "))
            user = int(input("User ID: "))
            register_task(Task(task, duration, read_date(), user))
        elif op == "2":
            for t in list_tasks():
                print(t)
        elif op == "3":
            id = int(input("Task ID: "))
            task = input("New task: ")
            duration = int(input("New duration (min): "))
            user = int(input("New user ID: "))
            start_date = read_date()
            state = input("New state: ")
            edit_task(id, Task(task, duration, start_date, user, state))
        elif op == "4":
            delete_task(int(input("Task ID: ")))
        elif op == "0":
            break


while True:
    print("\n=== MENU ===")
    print("1 - Tasks | 2 - Users | 0 - Exit")
    op = input("Option: ")

    if op == "1":
        menu_tasks()
    elif op == "2":
        menu_users()
    elif op == "0":
        break
