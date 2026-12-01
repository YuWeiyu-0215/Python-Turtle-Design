import turtle

t=turtle.Turtle()
t.speed(0)
t_width = 1
color_list = ['red','blue','green','yellow','magenta','cyan','orange','pink']

for i in range(1,41):
    t_width += i * 0.05
    t.width(t_width)
    t.color(color_list[i % 8])
    t.forward(2 + i * 5)
    t.right(45)

turtle.done()