import turtle

class Image():
    def __init__(self, img):
        screen = turtle.Screen()
        screen.setup(900, 900)
        screen.register_shape(img)
        screen.addshape(img)
        turtle.shape(img)
        turtle.mainloop()


