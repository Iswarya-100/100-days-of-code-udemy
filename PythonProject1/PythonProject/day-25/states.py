import pandas as pd

class States:

    def __init__(self):
        self.states = pd.read_csv("50_states.csv")
        self.guess = ""

    def print_states(self):
        print(self.states)

    def check_state(self, guess):
        if guess in self.states["state"].to_list():
            self.guess = guess
            return True
        else:
            print(self.states["state"])
            return False

    def get_corrs(self):
        row = self.states[self.states["state"] == self.guess].iloc[0]
        return row["x"], row["y"]