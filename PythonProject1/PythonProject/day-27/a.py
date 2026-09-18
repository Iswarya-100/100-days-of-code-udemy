import tkinter

window = tkinter.Tk()
window.title("My First GUI")
window.minsize(500, 300)

my_label = tkinter.Label(text="I am a Label", font=("Ariel", 24, "bold"))
my_label.pack()

def clicked():
    contents = my_entry.get()
    my_label.config(text=contents)


my_button = tkinter.Button(text="click me", command=clicked)
my_button.pack()

my_entry = tkinter.Entry()
my_entry.pack()


window.mainloop()