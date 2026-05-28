from tkinter import *
from tkinter import messagebox
from plyer import notification
import datetime
import threading
import time

# Main Window
root = Tk()
root.title("Task Alertness System")
root.geometry("500x400")

tasks = []

# Add Task Function
def add_task():
    task_name = task_entry.get()
    reminder_time = time_entry.get()

    if task_name == "" or reminder_time == "":
        messagebox.showwarning("Warning", "Please enter all details")
        return

    task_data = {
        "task": task_name,
        "time": reminder_time,
        "completed": False
    }

    tasks.append(task_data)

    task_listbox.insert(
        END,
        f"{task_name} | Time: {reminder_time} | Pending"
    )

    task_entry.delete(0, END)
    time_entry.delete(0, END)

# Mark Task Completed
def mark_completed(index):
    tasks[index]["completed"] = True

    task_listbox.delete(index)

    task_listbox.insert(
        index,
        f"{tasks[index]['task']} | Time: {tasks[index]['time']} | Completed"
    )

# Alarm Checking Function
def check_alarm():
    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")

        for index, task in enumerate(tasks):

            if (
                current_time == task["time"]
                and task["completed"] == False
            ):

                # Notification Popup
                notification.notify(
                    title="Task Reminder",
                    message=f"Complete your task: {task['task']}",
                    timeout=10
                )

                # Popup Message
                result = messagebox.askyesno(
                    "Task Completion",
                    f"Did you complete the task?\n\n{task['task']}"
                )

                if result:
                    mark_completed(index)

                # Avoid multiple alerts
                time.sleep(60)

        time.sleep(1)

# GUI Design
title_label = Label(
    root,
    text="Task Alertness System",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

Label(root, text="Enter Task").pack()

task_entry = Entry(root, width=40)
task_entry.pack(pady=5)

Label(root, text="Enter Reminder Time (HH:MM)").pack()

time_entry = Entry(root, width=40)
time_entry.pack(pady=5)

add_button = Button(
    root,
    text="Add Task",
    command=add_task,
    bg="lightblue"
)
add_button.pack(pady=10)

task_listbox = Listbox(root, width=60, height=10)
task_listbox.pack(pady=10)

# Start Alarm Thread
alarm_thread = threading.Thread(target=check_alarm)
alarm_thread.daemon = True
alarm_thread.start()

# Run Window
root.mainloop()
