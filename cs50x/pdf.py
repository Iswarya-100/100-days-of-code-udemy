import pdfplumber

from tkinter import Tk
from tkinter.filedialog import askopenfilename

class PDF:

    def __init__(self):
        Tk().withdraw()
        self.file = askopenfilename()
        self.all_text = ""

    def extract_text(self):
        with pdfplumber.open(self.file) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    self.all_text += text + "\n"

    def show_text(self):
        print(self.all_text)

pdf = PDF()
pdf.extract_text()
pdf.show_text()