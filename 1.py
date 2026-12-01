import turtle
t=turtle.Turtle()

t.pensize(5)
t.speed(0)
color_value = 1.0
color_step = color_value / 36

for i in range(36):
    color_value -= color_step
    t.color(0.5,1,color_value)

    for j in range(4):
        t.forward(100)
        t.left(90)

    t.left(10)

turtle.done()