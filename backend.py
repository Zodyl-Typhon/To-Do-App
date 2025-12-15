def save_tasks(tasks):
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(task + "\n")

tasks = []

try:
    with open("tasks.txt", "r") as f:
        tasks = [line.strip() for line in f.readlines()]
except FileNotFoundError:
    pass

while True:
    print("""\n To-Do List Menu
    Input the number of your desired command:
    1. Add Task, 2. Show Tasks, 3. Complete Task, 4. Quit \n""")

    command = input("Choose the command: ")

    match command:
        case "1":
            task = input("Add your new task: ")
            tasks.append(task)
            save_tasks(tasks)
            print(f"Task added: {task}")

        case "2":
            if not tasks:
                print("You have no tasks to show!")
            else:
                for n, m in enumerate(tasks, start=1):
                    print(f"{n}. {m}")
        case "3":
            if not tasks:
                print("You have no tasks to complete!")
            else:
                for n, m in enumerate(tasks, start=1):
                    print(f"{n}. {m}")

                while True:
                    completed = input("Which task do you wanna complete? Select the number: ")

                    if completed.isdigit():
                        completed = int(completed)
                        if completed <= len(tasks):
                             tasks.pop(completed-1)
                             save_tasks(tasks)
                             print(f"Task completed: {completed}")
                        else:
                            print("Invalid number, select a valid task!")
                    else:
                        print("Please enter a number!")

        case "4":
            print("Goodbye!")
            break

        case _:
            print("Invalid command!")

