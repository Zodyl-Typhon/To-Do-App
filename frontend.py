import tkinter as tk
from tkinter import messagebox

# --- Load tasks from file ---
tasks = []
try:
    with open("tasks.txt", "r") as f:
        tasks = [line.strip() for line in f.readlines()]
except FileNotFoundError:
    pass

# --- Save function ---
def save_tasks():
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(task + "\n")

# --- GUI Setup ---
root = tk.Tk()
root.title("To-Do List")
root.geometry("400x420")

# --- Frame for Listbox + Scrollbar ---
frame = tk.Frame(root)
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)
listbox = tk.Listbox(frame, width=50, height=15, yscrollcommand=scrollbar.set)
listbox.pack(side=tk.LEFT, fill=tk.BOTH)

scrollbar.config(command=listbox.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Populate listbox with tasks
for task in tasks:
    listbox.insert(tk.END, task)

# Entry to add new tasks
entry = tk.Entry(root, width=50)
entry.pack(pady=5)

# --- Button functions ---
def add_task():
    task = entry.get().strip()
    if task:
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
        save_tasks()
        messagebox.showinfo("Added", f"Task added: {task}")
    else:
        messagebox.showwarning("Warning", "Enter a task!")

def complete_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        task_done = tasks.pop(index)
        listbox.delete(index)
        save_tasks()
        messagebox.showinfo("Completed", f"Task completed: {task_done}")
    else:
        messagebox.showwarning("Warning", "Select a task to complete!")

# --- Buttons ---
btn_add = tk.Button(root, text="Add Task", width=20, command=add_task)
btn_add.pack(pady=5)

btn_complete = tk.Button(root, text="Complete Task", width=20, command=complete_task)
btn_complete.pack(pady=5)

btn_quit = tk.Button(root, text="Quit", width=20, command=root.destroy)
btn_quit.pack(pady=5)

root.mainloop()