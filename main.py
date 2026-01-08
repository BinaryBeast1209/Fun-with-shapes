import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")

pen = turtle.Turtle()
pen.speed(3)

# Equilateral Triangle
pen.penup()
pen.goto(-200, 0)
pen.pendown()
pen.fillcolor("yellow")
pen.begin_fill()

for _ in range(3):
    pen.forward(100)
    pen.left(120)

pen.end_fill()

# Rectangle
pen.penup()
pen.goto(0, 0)
pen.pendown()
pen.fillcolor("green")
pen.begin_fill()

for _ in range(2):
    pen.forward(150)
    pen.left(90)
    pen.forward(80)
    pen.left(90)

pen.end_fill()

# Hexagon
pen.penup()
pen.goto(200, 0)
pen.pendown()
pen.fillcolor("pink")
pen.begin_fill()

for _ in range(6):
    pen.forward(70)
    pen.left(60)

pen.end_fill()

pen.hideturtle()
turtle.done()
