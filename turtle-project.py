import turtle
turtle.pensize(1)
turtle.bgcolor('black')
turtle.pencolor('white')
turtle.speed(20)
def animated():
    turtle.forward(80)
    turtle.left(80)
    turtle.forward(80)
    turtle.left(80)
    turtle.forward(80)
    turtle.left(80)

for i in range(360):
    animated()
    turtle.left(85)
turtle.done()