import turtle
import draw_sun
import draw_island
import draw_shark

screen = turtle.Screen()
screen.setup(1280,720)
screen.bgcolor("aliceblue")

t = turtle.Turtle()
t.speed(3)
t.pensize(10)

# sea
t.penup()
t.goto(700, -100)
t.pendown()
t.color("royalblue")
t.begin_fill()

t.goto(700, -400)
t.goto(-700, -400)
t.goto(-700, -100)
t.goto(700, -100)
t.end_fill()

alex = turtle.Turtle()
alex.speed(3)

bob = turtle.Turtle()
bob.speed(3)

draw_sun.draw_sun(t, 480, 220)
draw_island.draw_island(alex, -58, -50)
draw_shark.draw_shark(bob, 140, -120)

t.hideturtle()
alex.hideturtle()
bob.hideturtle()
screen.mainloop()