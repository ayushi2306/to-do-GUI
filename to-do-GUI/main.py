import tkinter as tk
from tkinter import messagebox

tasks = []


def add_task():
    task = entry.get().strip()

    if task == "":
        messagebox.showwarning("Warning", "Task cannot be empty!")
        return

    tasks.append(task)

    update_list()

    entry.delete(0, tk.END)


def delete_task():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a task first!")
        return

    tasks.pop(selected[0])

    update_list()


def update_list():
    listbox.delete(0, tk.END)

    for index, task in enumerate(tasks, start=1):
        listbox.insert(tk.END, f"{index}. {task}")


root = tk.Tk()
root.title("To Do List")
root.geometry("400x400")

entry = tk.Entry(root, width=30)
entry.pack(pady=10)

add_button = tk.Button(root, text="Add Task", command=add_task)
add_button.pack()

listbox = tk.Listbox(root, width=40, height=10)
listbox.pack(pady=10)

delete_button = tk.Button(root, text="Delete Task", command=delete_task)
delete_button.pack()

root.mainloop()