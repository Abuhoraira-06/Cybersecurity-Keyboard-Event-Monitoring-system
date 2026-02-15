import tkinter as tk
from tkinter import scrolledtext, messagebox
import json
import time

key_list = []
running = False
last_key_time = None

def update_json_file():
    with open("logs.json", "w") as f:
        json.dump(key_list, f, indent=4)

def update_text_file(event):
    with open("logs.txt", "a") as f:
        f.write(event + "\n")

def show_log(event):
    log_box.insert(tk.END, event + "\n")
    log_box.see(tk.END)

def key_pressed(event):
    global last_key_time

    if not running:
        return

    current_time = time.time()

    if last_key_time:
        interval = round(current_time - last_key_time, 3)
    else:
        interval = 0

    last_key_time = current_time

    event_data = {
        "Key": event.keysym,
        "Interval": interval
    }

    event_text = f"[PRESS] {event.keysym} | Interval: {interval}s"

    key_list.append(event_data)
    update_json_file()
    update_text_file(event_text)
    show_log(event_text)

def start_monitor():
    global running
    if running:
        messagebox.showinfo("Info", "Monitor already running")
        return

    running = True
    status_label.config(text="● STATUS: RUNNING", fg="#00ff88")

def stop_monitor():
    global running
    if not running:
        messagebox.showinfo("Info", "Monitor not running")
        return

    running = False
    status_label.config(text="● STATUS: STOPPED", fg="red")

def clear_logs():
    global key_list
    log_box.delete(1.0, tk.END)
    key_list = []
    open("logs.txt", "w").close()
    update_json_file()
    messagebox.showinfo("Cleared", "All logs cleared successfully")

root = tk.Tk()
root.title("Cybersecurity Keyboard Event Monitoring system")
root.geometry("700x500")
root.configure(bg="#0f172a")
root.resizable(False, False)

root.bind("<KeyPress>", key_pressed)

title = tk.Label(
    root,
    text="Cybersecurity Keyboard Event Monitoring system",
    font=("Consolas", 18, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)
title.pack(pady=15)

status_label = tk.Label(
    root,
    text="● STATUS: STOPPED",
    font=("Consolas", 12, "bold"),
    bg="#0f172a",
    fg="red"
)
status_label.pack(pady=5)

btn_frame = tk.Frame(root, bg="#0f172a")
btn_frame.pack(pady=10)

tk.Button(
    btn_frame, text="▶ START",
    bg="#16a34a", fg="white",
    font=("Consolas", 11, "bold"),
    width=12, command=start_monitor
).grid(row=0, column=0, padx=10)

tk.Button(
    btn_frame, text="■ STOP",
    bg="#dc2626", fg="white",
    font=("Consolas", 11, "bold"),
    width=12, command=stop_monitor
).grid(row=0, column=1, padx=10)

tk.Button(
    btn_frame, text="🧹 CLEAR",
    bg="#2563eb", fg="white",
    font=("Consolas", 11, "bold"),
    width=12, command=clear_logs
).grid(row=0, column=2, padx=10)

log_box = scrolledtext.ScrolledText(
    root,
    width=85,
    height=15,
    bg="#020617",
    fg="#22c55e",
    font=("Consolas", 10),
    insertbackground="white"
)
log_box.pack(pady=15)

footer = tk.Label(
    root,
    text="Logs saved locally in logs.json & logs.txt | Educational Use Only",
    font=("Consolas", 9),
    bg="#0f172a",
    fg="#94a3b8"
)
footer.pack(side="bottom", pady=10)

root.mainloop()
