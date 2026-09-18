class Animal:

    def __init__(self):
        self.num_of_eyes = 2

    def breathe(self):
        print("inhale, exhale")


class Fish(Animal):

    def __init__(self):
        Animal.__init__(self)

    def breathe(self):
        super().breathe()
        print("doing under water")
    def swim(self):
        print("moving in water")


nemo = Fish()
nemo.swim()
nemo.breathe()
print(nemo.num_of_eyes)