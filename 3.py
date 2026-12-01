import turtle
import colorsys

t = turtle.Turtle()
t.width(2)
t.speed(0)

turtle.colormode(1.0)

# 总共绘制124条线
line_index = 0
total_lines = 124

# 绘制线条，同时设置彩虹颜色
def draw_line(x1, y1, x2, y2):
    # HSV颜色模式：改变色相，得到不同颜色
    hue = line_index / (total_lines - 1)
    color = colorsys.hsv_to_rgb(hue, 1, 1)

    t.color(color)
    t.penup()
    t.goto(x1, y1)
    t.pendown()
    t.goto(x2, y2)


# 第一组线条
for i in range(0, 301, 10):
    draw_line(i-150, -150, -150, 150-i)
    line_index += 1

# 第二组线条
for i in range(0, 301, 10):
    draw_line(i-150, -150, 150, i-150)
    line_index += 1

# 第三组线条
for i in range(0, 301, 10):
    draw_line(150-i, 150, 150, i-150)
    line_index += 1

# 第四组线条
for i in range(0, 301, 10):
    draw_line(150-i, 150, -150, 150-i)
    line_index += 1

turtle.done()
