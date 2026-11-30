import psutil
import tkinter as tk
from tkinter import ttk
root = tk.Tk()
root.title("System monitor")
root.geometry("500x300")
root.configure(bg="#404b5c")
root.iconbitmap("icon.ico")

cpu_bar = ttk.Progressbar(
    root,
    length=300,
    maximum=100,
    mode="determinate"
)

ram_bar = ttk.Progressbar(
    root,
    length=300,
    maximum=100,
    mode="determinate"
)

disk_bar = ttk.Progressbar(
    root,
    length=300,
    maximum=100,
    mode="determinate"
)

cpu_bar.place(x=50, y=50)
ram_bar.place(x=50, y=100)
disk_bar.place(x=50, y=150)

label1 = tk.Label(root, text = "CPU%", bg='#404b5c', fg='white')
label2 = tk.Label(root, text = "RAM%", bg='#404b5c', fg='white')
label3 = tk.Label(root, text = "DISK%", bg='#404b5c', fg='white')
label1.pack()
label2.pack()
label3.pack()
label1.place(x=375, y=50)
label2.place(x=375, y= 100)
label3.place(x=375, y=150)

def update():
    cpu_u = psutil.cpu_percent(interval=None)
    ram_u = psutil.virtual_memory().percent
    disk_u = psutil.disk_usage("C:\\").percent

    cpu_bar["value"] = cpu_u
    ram_bar["value"] = ram_u
    disk_bar["value"] = disk_u

    root.after(350, update)

    label1.config(text = f"CPU usage: {cpu_u}%")
    label2.config(text = f"RAM usage: {ram_u}%")
    label3.config(text = f"Disk C: used: {disk_u}%")

update()
root.mainloop()