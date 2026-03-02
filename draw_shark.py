import turtle

# screen = turtle.Screen()
# screen.setup(1280, 720)

# bob = turtle.Turtle()
# bob.speed(3)
# bob.pensize(8)
    
# # head
# bob.penup()
# bob.goto(-60, 0)
# bob.pendown()
# bob.color("black", "lightblue")
# bob.begin_fill()
# bob.circle(60)
# bob.end_fill()

# # fin
# bob.penup()
# bob.goto(0, 85)
# bob.pendown()
# bob.begin_fill()
# bob.goto(30, 80)
# bob.goto(0, 50)
# bob.goto(0, 85)
# bob.end_fill()

# # eyes
# bob.color("black")
# for x in [-80, -30]:
#     bob.penup()
#     bob.goto(x, 70)
#     bob.pendown()
#     bob.begin_fill()
#     bob.circle(5)
#     bob.end_fill()

# # cheeks
# bob.color("pink")
# for cheek_x in [-90, -20]:
#     bob.penup()
#     bob.goto(cheek_x, 35)
#     bob.pendown()
#     bob.begin_fill()
#     bob.circle(8)
#     bob.end_fill()

# # mouth
# bob.pensize(3)
# bob.penup()
# bob.goto(-65, 55)
# bob.pendown()
# bob.color("black")
# bob.goto(-55, 60)
# bob.goto(-40, 55)

# # tongue
# bob.penup()
# bob.goto(-55, 60)
# bob.pendown()
# bob.color("black", "tomato")
# bob.begin_fill()
# bob.goto(-54, 42)
# bob.goto(-44, 56)
# bob.goto(-56, 58)
# bob.end_fill()

def draw_shark(bob, x, y):
    bob.pensize(5)

    # head
    bob.penup()
    bob.goto(x - 60, y)
    bob.pendown()
    bob.color("black", "lightblue")
    bob.begin_fill()
    bob.circle(50)
    bob.end_fill()

    # fin
    bob.penup()
    bob.goto(x, y + 85)
    bob.pendown()
    bob.begin_fill()
    bob.goto(x + 30, y + 80)
    bob.goto(x, y + 50)
    bob.goto(x, y + 85)
    bob.end_fill()

    # eyes
    bob.color("black")
    for eye_x in [x - 80, x - 30]:
        bob.penup()
        bob.goto(eye_x, y + 70)
        bob.pendown()
        bob.begin_fill()
        bob.circle(5)
        bob.end_fill()

    # cheeks
    bob.color("pink")
    for cheek_x in [x - 90, x - 20]:
        bob.penup()
        bob.goto(cheek_x, y + 35)
        bob.pendown()
        bob.begin_fill()
        bob.circle(8)
        bob.end_fill()

    # mouth
    bob.pensize(3)
    bob.color("black")
    bob.penup()
    bob.goto(x - 65, y + 55)
    bob.pendown()
    bob.goto(x - 55, y + 60)
    bob.goto(x - 40, y + 55)

    # tongue
    bob.penup()
    bob.goto(x - 55, y + 60)
    bob.pendown()
    bob.color("black", "tomato")
    bob.begin_fill()
    bob.goto(x - 54, y + 42)
    bob.goto(x - 44, y + 56)
    bob.goto(x - 56, y + 58)
    bob.end_fill()

# bob.hideturtle()
# screen.mainloop()