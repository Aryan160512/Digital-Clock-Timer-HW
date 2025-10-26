import tkinter as tk
import time

window = tk.Tk()
window.title('Timer App')
window.geometry('800x800')

heading = tk.Label(window, text = 'Timer App', font = ('Verdana', 30), fg = 'yellow', bg = 'black', width = 50, height = 2)
heading.pack()

def timer():
    tempTime = int(hours.get()) * 3600


hours = tk.StringVar(value = '00')
minutes = tk.StringVar(value = '00')
seconds = tk.StringVar(value = '00')

h = tk.Entry(window)
h.pack(pady = 20)

m = tk.Entry(window)
m.pack(pady = 20)

s = tk.Entry(window)
s.pack(pady = 20)

window.mainloop()