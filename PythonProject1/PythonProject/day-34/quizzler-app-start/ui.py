from tkinter import *
from quiz_brain import QuizBrain
from pandas.core.interchange import column

THEME_COLOR = "#375362"

class QuizInterface:

    def __init__(self, quiz: QuizBrain):
        self.quiz = quiz
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20, pady=20, background=THEME_COLOR)

        self.score = 0
        self.score_label = Label(self.window, text=f"Score : 0", background=THEME_COLOR, fg="white")
        self.score_label.grid(row=0, column=1)

        # self.question_box = Label(self.window, text="Question goes here", font=("Ariel", 20, "italic"), height=10, width=25)
        # self.question_box.grid(row=1, column=0, columnspan=2)

        self.canvas = Canvas(width=300, height=250)
        self.question_text = self.canvas.create_text(150, 125, text="Question Goes Here", font=("Ariel", 20, "italic"), fill=THEME_COLOR, width=280)
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)

        self.right_img = PhotoImage(file="./images/true.png")
        self.wrong_img = PhotoImage(file="./images/false.png")

        self.crt_button = Button(image=self.right_img, command=self.pressed_true,  highlightthickness=0)
        self.crt_button.grid(row=2, column=0)

        self.incrt_button = Button(image=self.wrong_img, command=self.pressed_false, highlightthickness=0)
        self.incrt_button.grid(row=2, column=1)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
            self.score_label.config(text=f"Score : {self.quiz.score}")
        else:
            self.canvas.itemconfig(self.question_text, text="The End")
            self.crt_button.config(state="disabled")
            self.incrt_button.config(state="disabled")

    def pressed_true(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)

    def pressed_false(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self, is_right):
        if is_right:
            self.canvas.config(bg = "green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)
