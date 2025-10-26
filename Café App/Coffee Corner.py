import tkinter as tk
from tkinter import messagebox
from tkinter import Menu

window = tk.Tk()
window.title('Café App - Coffee Corner')
window.geometry('800x800')

def showSummaryPage():
    if not emailEntry.get() or not passwordEntry.get() or not coffeeType.get():
        messagebox.showerror("Missing Information", "Please fill in all required fields.")
    
    else:
        summary = tk.Toplevel(window)
        summary.geometry('800x800')
        summary.title('Summary')

        heading1 = tk.Label(summary, text = 'Coffee Corner - Your Summary Order', font = ('Verdana', 30), fg = '#FFD78D', bg = '#945923',  width = 400, height = 2)
        heading1.pack()

        tk.Label(summary, text = f'Email: {emailEntry.get()}', font = ('Verdana', 15)).pack(pady = 20)
        tk.Label(summary, text = f'Password: {passwordEntry.get()}', font = ('Verdana', 15)).pack(pady = 20)
        tk.Label(summary, text = f'Coffee Type: {coffeeType.get()}', font = ('Verdana', 15)).pack(pady = 20)
        tk.Label(summary, text = f'Extra Sugar: {extraSugar.get()}', font = ('Verdana', 15)).pack(pady = 20)
        tk.Label(summary, text = f'Whipped Cream: {whippedCream.get()}', font = ('Verdana', 15)).pack(pady = 20)
        tk.Label(summary, text = f'Chocolate Syrup: {chocSyrup.get()}', font = ('Verdana', 15)).pack(pady = 20)

def aboutBox():
    messagebox.showinfo('About this Project', 
                        '''Name: Aryan Bandi

Date Made: 26/10/25

Project Title: Coffee Corner''')
    
def resetOrder():
    emailEntry.delete(0, tk.END)
    passwordEntry.delete(0, tk.END)
    coffeeType.set(0)
    extraSugar.set(False)
    whippedCream.set(False)
    chocSyrup.set(False)


heading = tk.Label(window, text = 'Coffee Corner', font = ('Verdana', 30), fg = '#FFD78D', bg = '#945923',  width = 400, height = 2)
heading.pack()

menubar = Menu(window)
window.config(menu = menubar)

fileMenu = Menu(menubar, tearoff = 0)
menubar.add_cascade(label = 'File', menu = fileMenu)
fileMenu.add_command(label = 'New Order', command = resetOrder)
fileMenu.add_separator()
fileMenu.add_command(label = 'Exit', command = window.destroy)

helpMenu = Menu(menubar, tearoff = 0)
menubar.add_cascade(label = 'Help', menu = helpMenu)
helpMenu.add_command(label = 'About', command = aboutBox)


customerInfo = tk.Label(window, text = 'For security purposes, please enter your Email and Password.', font = ('Verdana', 11))
customerInfo.pack(pady = 20)

emailText = tk.Label(window, text = 'Email: ', font = ('Verdana', 14))
emailText.place(x = 30, y = 175)

emailEntry = tk.Entry(window, font = ('Verdana', 20))
emailEntry.pack()

passwordText = tk.Label(window, text = 'Password: ', font = ('Verdana', 14))
passwordText.place(x = 30, y = 225)

passwordEntry = tk.Entry(window, font = ('Verdana', 20), show = '•')
passwordEntry.pack(pady = 20)


coffeeType = tk.StringVar(value = 0)

coffeeTypeQ = tk.Label(window, text = 'What type of coffee would you like?', font = ('Verdana', 15))
coffeeTypeQ.pack()

espresso = tk.Radiobutton(window, text = 'Espresso', font = ('Verdana', 15), value = 'Espresso', variable = coffeeType)
espresso.pack(pady = 10)

latte = tk.Radiobutton(window, text = 'Latte', font = ('Verdana', 15), value = 'Latte', variable = coffeeType)
latte.pack(pady = 10)

cappuccino = tk.Radiobutton(window, text = 'Cappuccino', font = ('Verdana', 15), value = 'Cappucino', variable = coffeeType)
cappuccino.pack(pady = 10)


extraSugar = tk.BooleanVar(value = False)
whippedCream = tk.BooleanVar(value = False)
chocSyrup = tk.BooleanVar(value = False)

addonsQ = tk.Label(window, text = 'What addons would you like?', font = ('Verdana', 15))
addonsQ.pack(pady = 20)

extraSugarBox = tk.Checkbutton(window, text = 'Extra Sugar', font = ('Verdana', 15), variable = extraSugar)
extraSugarBox.pack(pady = 10)

whippedCreamBox = tk.Checkbutton(window, text = 'Whipped Cream', font = ('Verdana', 15), variable = whippedCream)
whippedCreamBox.pack(pady = 10)

chocSyrupBox = tk.Checkbutton(window, text = 'Chocolate Syrup', font = ('Verdana', 15), variable = chocSyrup)
chocSyrupBox.pack(pady = 10)
 
submit = tk.Button(window, text = 'Submit Order',  font = ('Verdana', 15), fg = 'red',  command = showSummaryPage)
submit.pack(pady = 10)
window.mainloop()