from tkinter import *
from tkinter.ttk import *

from time import strftime

root = Tk()
root.title('CSE A BClock')


def time():
    string = strftime('%H:%M:%S %p')
    lbl.config(text=string)
    lbl.after(1000, time)


lbl = Label(root, font=('aRIAL', 40,  'bold'),
            background='green',
            background='blue')

lbl.pack(anchor='center')
time()
mainloop()
