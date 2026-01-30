import turtle

screen = turtle.Screen()
screen.title("Fun with Shapes")
screen.bgcolor("lightblue")

t = turtle.Turtle()
t.shape("turtle")
t.speed(3)
t.width(3)

t.penup()
t.goto(-200, 0)
t.pendown()

t.fillcolor("yellow")
t.begin_fill()
for i in range(3):
    t.forward(100)
    t.left(120)
t.end_fill()

t.penup()
t.goto(0, 0)
t.pendown()

t.fillcolor("green")
t.begin_fill()
for i in range(2):
    t.forward(150)
    t.left(90)
    t.forward(80)
    t.left(90)
t.end_fill()


t.penup()
t.goto(200, 0)
t.pendown()

t.fillcolor("orange")
t.begin_fill()
for i in range(6):
    t.forward(80)
    t.left(60)
t.end_fill()

t.hideturtle()
screen.mainloop()
