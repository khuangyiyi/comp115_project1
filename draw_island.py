import turtle

# screen = turtle.Screen()
# screen.setup(1280, 720)

# alex = turtle.Turtle()
# alex.speed(3)
# alex.pensize(10)

# #position
# x = 0
# y = -50

# # draw the bottom part of the island
# alex.penup()
# alex.goto(x - 400, y - 35)   # starting point
# alex.pendown()
# alex.color("goldenrod")
# alex.begin_fill()
# alex.goto(x, y - 35)         # top right edge of bottom
# alex.goto(x - 20, y - 70)    # bottom right edge
# alex.goto(x - 330, y - 70)   # bottom left edge
# alex.goto(x - 400, y - 35)   # back to start
# alex.end_fill()

# # draw the top part of the island
# alex.penup()
# alex.goto(x - 400, y - 35)   # starting point again
# alex.pendown()
# alex.color("limegreen")
# alex.begin_fill()
# alex.goto(x - 350, y + 5)    # left upper curve
# alex.goto(x - 240, y + 50)   # top peak
# alex.goto(x - 50, y + 5)     # right upper curve
# alex.goto(x, y - 35)         # right bottom edge
# alex.goto(x - 400, y - 35)   # back to start
# alex.end_fill()

def draw_island(alex, x, y):

    # draw the bottom part of the island
    alex.penup()
    alex.goto(x - 400, y - 35)   # starting point
    alex.pendown()
    alex.color("goldenrod")
    alex.begin_fill()
    alex.goto(x, y - 35)         # top right edge of bottom
    alex.goto(x - 20, y - 70)    # bottom right edge
    alex.goto(x - 330, y - 70)   # bottom left edge
    alex.goto(x - 400, y - 35)   # back to start
    alex.end_fill()

    # draw the top part of the island
    alex.penup()
    alex.goto(x - 400, y - 35)   # starting point again
    alex.pendown()
    alex.color("limegreen")
    alex.begin_fill()
    alex.goto(x - 350, y + 5)    # left upper curve
    alex.goto(x - 240, y + 50)   # top peak
    alex.goto(x - 50, y + 5)     # right upper curve
    alex.goto(x, y - 35)         # right bottom edge
    alex.goto(x - 400, y - 35)   # back to start
    alex.end_fill()

# alex.hideturtle()
# screen.mainloop()