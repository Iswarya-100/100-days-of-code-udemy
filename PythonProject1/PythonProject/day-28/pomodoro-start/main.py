from tkinter import *
import math
from turtledemo.chaos import coosys

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

reps = 0
timer = None
# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    global timer
    window.after_cancel(timer)
    canvas.itemconfig(time_text, text=f"00:00")
    timer_label.config(fg=GREEN, bg=YELLOW, text="Timer", font=(FONT_NAME, 35, "bold"))
    check_mark.config( text="✔️", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 20, "bold"))

    global reps
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps

    reps += 1

    work_secs = WORK_MIN * 60
    short_break_secs = SHORT_BREAK_MIN * 60
    long_break_secs = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        timer_label.config(text="Break", fg=RED)
        count_down(long_break_secs)

    elif reps % 2 == 0:
        timer_label.config(text="Break", fg=PINK)
        count_down(short_break_secs)

    else:
        timer_label.config(text="Work", fg=GREEN)
        count_down(work_secs)


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def count_down(count):

    count_mins = math.floor(count / 60)
    count_secs = count % 60

    if count_secs < 10:
        count_secs = f"0{count_secs}"

    canvas.itemconfig(time_text, text=f"{count_mins}:{count_secs}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()
        marks = ""
        work_session = math.floor(reps/2)
        for _ in range(work_session):
            marks += "✔️"
        print(marks)
        check_mark.config(text=marks,  fg=GREEN, bg=YELLOW, font=(FONT_NAME, 20, "bold"))


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(pady=100, bg=YELLOW)
window.minsize(height=500, width=500)
# window.after(1000, count_down, 5)

timer_label = Label(window, fg=GREEN, bg=YELLOW, text="Timer", font=(FONT_NAME, 35, "bold"))
timer_label.pack()


canvas = Canvas(width=200, height=223, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100, 111, image=tomato_img)
time_text = canvas.create_text(100, 135, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.pack()

start_button = Button(window, text="start", highlightthickness=0, command=start_timer)
start_button.place(x=50, y=250)

reset_button = Button(window, text="reset", highlightthickness=0, command=reset_timer)
reset_button.place(x=400, y=250)

check_mark = Label(window, text="✔️", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 20, "bold"))
check_mark.place(x=220, y=300)

window.mainloop()