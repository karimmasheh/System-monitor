import psutil
import tkinter as tk
from tkinter import ttk #Для шкалы
root = tk.Tk()
root.title("System monitor")
root.geometry("500x200")
root.configure(bg="#404b5c")

#print(psutil.cpu_percent(interval=1))
#print(psutil.virtual_memory().percent)

cpu_bar = ttk.Progressbar(
    root,
    length=300,
    maximum=100,
    mode="determinate"
)

cpu_bar.pack()

ram_bar = ttk.Progressbar(
    root,
    length=300,
    maximum=100,
    mode="determinate"
)

ram_bar.pack()

cpu_bar.place(x=50, y=50)
ram_bar.place(x=50, y=100)

label1 = tk.Label(root, text = "CPU%", bg='#404b5c', fg='white')
label2 = tk.Label(root, text = "RAM%", bg='#404b5c', fg='white')
label1.pack()
label2.pack()
label1.place(x=375, y=50)
label2.place(x=375, y= 100)

def update():
    cpu_n = psutil.cpu_percent(interval=None)
    ram_n = psutil.virtual_memory().percent

    cpu_bar["value"] = cpu_n
    ram_bar["value"] = ram_n

    root.after(350, update)

    label1.config(text = f"CPU usage: {cpu_n}%")
    label2.config(text = f"RAM usage: {ram_n}%")

update()
root.mainloop()