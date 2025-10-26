import tkinter as tk
from time import strftime

window = tk.Tk()
window.title('Digital Clock')
window.geometry('800x800')

heading = tk.Label(window, text = 'Digital Clock', font = ('Verdana', 30), fg = 'yellow', bg = 'black', width = 50, height = 2)
heading.pack()

def digTime():
    date = strftime('%I : %M : %S : %p   %d / %m / %y ')
    print(date)
    dateLabel.config(text = date)
    dateLabel.after(1000, digTime)
    

dateLabel = tk.Label(window, text = 'Digital Clock', font = ('Verdana', 20))
dateLabel.pack(pady = 20)
button = tk.Button(window, text = 'Show Time', font = ('Verdana', 20), command = digTime)
button.pack(pady = 20)


window.mainloop()