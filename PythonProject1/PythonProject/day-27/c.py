import tkinter as tk

window = tk.Tk()
window.minsize(width=200, height=200)

l1 = tk.Label(text="Label-1")
l1.grid(row=0, column=0)

l2 = tk.Label(text="Label-2")
l2.grid(row=0, column=2)

b1 = tk.Button(text="Button-1")
b1.grid(row=1, column=1)

e1 = tk.Entry()
e1.grid(row=2, column=3)

window.mainloop()