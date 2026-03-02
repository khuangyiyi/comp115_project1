import turtle

# screen = turtle.Screen()
# screen.setup(1280, 720)

# t = turtle.Turtle()
# t.speed(3)
# t.pensize(10)
# t.pencolor("orange")

# width = screen.window_width()
# height = screen.window_height()

# # top right corner position
# x = width / 2 - 160
# y = height / 2 - 140

# # draw spiral
# t.penup()
# t.goto(x, y)
# t.setheading(120)
# t.pendown()

# length = 5
# for i in range(20):
#     t.forward(length)
#     t.right(33)
#     length += 1

# # draw rays
# rays = [
#     (x + 10,  y + 95, 90),
#     (x - 25,  y + 80, 125),
#     (x - 55,  y + 45, 155),
#     (x - 65,  y + 5, 180),
#     (x - 45,  y - 35, 220),
#     (x - 5,   y - 60, 260),
#     (x + 30,  y - 55, 290),
#     (x + 65,  y - 25, 325),
#     (x + 75,  y + 10, 0),
#     (x + 45,  y + 70, 50),
# ]

# for ray_x, ray_y, angle in rays:
#     t.penup()
#     t.goto(ray_x, ray_y)
#     t.setheading(angle)
#     t.pendown()
#     t.forward(15)

# width = screen.window_width()
# height = screen.window_height()

def draw_sun(t, x, y):
    t.pensize(5)
    t.color("orange")

    # draw spiral
    t.penup()
    t.goto(x, y)
    t.setheading(120)
    t.pendown()

    length = 5
    for i in range(20):
        t.forward(length)
        t.right(33)
        length += 1

    # draw rays
    rays = [
        (x + 10,  y + 95, 90),
        (x - 25,  y + 80, 125),
        (x - 55,  y + 45, 155),
        (x - 65,  y + 5, 180),
        (x - 45,  y - 35, 220),
        (x - 5,   y - 60, 260),
        (x + 30,  y - 55, 290),
        (x + 65,  y - 25, 325),
        (x + 75,  y + 10, 0),
        (x + 45,  y + 70, 50),
    ]

    for ray_x, ray_y, angle in rays:
        t.penup()
        t.goto(ray_x, ray_y)
        t.setheading(angle)
        t.pendown()
        t.forward(15)

# t.hideturtle()
# screen.mainloop()