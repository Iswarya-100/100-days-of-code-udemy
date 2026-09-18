import turtle

screen = turtle.Screen()
screen.bgpic("tn_map.gif")

def get_mouse_click_coor(x, y):
    print([x, y])

screen.onscreenclick(get_mouse_click_coor)

turtle.mainloop()