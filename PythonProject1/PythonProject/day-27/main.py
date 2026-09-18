import tkinter as tk

def convert():
    ip = int(miles_ip.get())
    op = round(1.6 * ip, 2)

    km_op.config(text=f"{op}")

window = tk.Tk()
window.minsize(width=500, height=500)

iet = tk.Label(text="Is Equal To")
iet.grid(row=1, column=0)

km_op = tk.Label(text="0")
km_op.grid(row=1, column=1)

km = tk.Label(text="km")
km.grid(row=1, column=2)

calc = tk.Button(text="Calculate", command=convert)
calc.grid(row=2, column=1)

# row 0
miles_ip = tk.Entry()
miles_ip.grid(row=0, column=1)

m = tk.Label(text="Miles")
m.grid(row=0, column=2)




window.mainloop()