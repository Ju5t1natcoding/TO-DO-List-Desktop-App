# To-Do List desktop app with a reminder feature
# by Iustin-Alexandru Frățeanu

import tkinter as tk
from tkinter import messagebox, ttk
import threading
import time
import plyer # pip install plyer
import json
import os

def rem():
    try:
        plyer.notification.notify(
            title = "Reminder",
            message = "Don't forget to check your to-do list!",
            app_name = "TO-DO List"
        )
    except Exception as e:
        print("Error:", e)
        messagebox.showinfo("Reminder", "Don't forget to check your to-do list!")

win = tk.Tk()
win.title("TO-DO List")
win.configure(bg = '#0D1117')

style = ttk.Style()
style.theme_use('clam')
style.configure('Neon.TFrame', bg = '#0D1117')

wn = tk.Frame(win, bg = '#0D1117')
wn.pack(fill = 'x', pady = 20)

lbl = tk.Label(wn, text = "TO-DO LIST", font=("Helvetica", 32), fg = "blue", bg = '#0D1117')
lbl.pack(pady = 20)

lbl1 = tk.Label(wn, text = "Add your tasks below:", font=("Helvetica", 14), bg = '#0D1117', fg = "white")
lbl1.pack(pady = 10)

task = []

wn2 = tk.Frame(win, bg = '#0D1117')
wn2.pack(fill = 'x', padx = 20,pady = 10)

ipt = tk.Entry(wn2, font = ("Helvetica", 14))
ipt.pack(pady = 15)

scrl = tk.Frame(win, bg = '#0D1117')
scrl.pack(fill = 'both', expand = True, padx = 20, pady = 10)

canvas = tk.Canvas(scrl, bg = '#161B22', highlightthickness = 0)
scrlbr = ttk.Scrollbar(scrl, orient = "vertical", command = canvas.yview)
scrlfr = tk.Frame(canvas, bg = '#161B22')

scrlfr.bind("<Configure>", lambda e: canvas.configure(scrollregion = canvas.bbox("all")))

canvas.create_window((0, 0), window = scrlfr, anchor = "nw")
canvas.configure(yscrollcommand = scrlbr.set)

canvas.pack(side = "left", fill = "both", expand = True)
scrlbr.pack(side = "right", fill = "y")

def on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

def bind_mousewheel(event):
    canvas.bind_all("<MouseWheel>", on_mousewheel)

def unbind_mousewheel(event):
    canvas.unbind_all("<MouseWheel>")

canvas.bind('<Enter>', bind_mousewheel)
canvas.bind('<Leave>', unbind_mousewheel)

separator = tk.Frame(win, bg = '#0D1117')
separator.pack(fill = 'x', padx = 20, pady = 10)

def load_tasks():
    try:
        with open("tasks.json", "r", encoding = "utf-8") as f:
            tasks = json.load(f)

        for t in tasks:
            var = tk.BooleanVar()
            cb = tk.Checkbutton(scrlfr, text = t, font = ("Helvetica", 14), variable = var, bg = '#0D1117', fg = "white", selectcolor = '#0D1117', activebackground = '#0D1117', activeforeground = "white", anchor = 'w')
            cb.pack(pady = 5, fill = 'x', padx = 10)

            task.append((cb, var))

        canvas.configure(scrollregion = canvas.bbox("all"))
        canvas.yview_moveto(1.0)
    except FileNotFoundError:
        pass
    except json.JSONDecodeError:
        messagebox.showerror("Error", "Failed to load tasks. The tasks file is corrupted.")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")

load_tasks()

def add_task():
    if (ipt.get() == ""):
        return

    var = tk.BooleanVar()
    cb = tk.Checkbutton(scrlfr, text = ipt.get(), font = ("Helvetica", 14), variable = var, bg = '#0D1117', fg = "white", selectcolor = '#0D1117', activebackground = '#0D1117', activeforeground = "white", anchor = 'w')
    cb.pack(pady = 5, fill = 'x', padx = 10)

    task.append((cb, var))
    ipt.delete(0, tk.END)

    canvas.configure(scrollregion = canvas.bbox("all"))
    canvas.yview_moveto(1.0)

def if_enter(event):
    add_task()

ipt.bind("<Return>", if_enter)

btn = tk.Button(wn2, text = "Add Task", font = ("Helvetica", 16), command = lambda: add_task())
btn.pack(pady = 15)

def remove_task():
    remaining = []

    for cb, var in task:
        if var.get():
            cb.destroy()
        else:
            remaining.append((cb, var))

    task.clear()
    task.extend(remaining)

    canvas.configure(scrollregion = canvas.bbox("all"))

stop_thread = False

def notify():
    global stop_thread
    while not stop_thread:
        time.sleep(3600)

        if len(task) > 0:
            rem()

def if_remove():
    global stop_thread
    while not stop_thread:
        time.sleep(1)

        if len(task) > 0:
            remove_task()

def quit_app():
    global stop_thread
    stop_thread = True

    def save():
        tasks_to_save = [cb.cget("text") for cb, var in task]

        with open("tasks.json", "w", encoding = "utf-8") as f:
            json.dump(tasks_to_save, f, ensure_ascii = False, indent = 2)

    save()
    win.quit()
    win.destroy()

btmf = tk.Frame(win, bg = '#0D1117')
btmf.pack(fill = 'x', pady = 20)

quit_btn = tk.Button(btmf, text = "Quit", font = ("Helvetica", 16), command = quit_app, fg = "red")
quit_btn.pack(pady = 15)

notify_thread = threading.Thread(target = notify, daemon = True)
remove_thread = threading.Thread(target = if_remove, daemon = True)
notify_thread.start()
remove_thread.start()

win.protocol("WM_DELETE_WINDOW", quit_app)

win.geometry("1200x800")
win.mainloop()

print("Application closed.")
