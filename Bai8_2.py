import turtle, random

colors = ["red", "green", "blue", "orange", "purple", "pink", "yellow"]
painter = turtle.Turtle()
painter.pensize(3)

for i in range(10):
    color = random.choice(colors)
    painter.pencolor(color)
    painter.forward(100)  # Sửa từ painter.title(100) thành painter.forward(100)
    painter.right(30)
    painter.left(60)
    painter.setposition(0, 0)

turtle.done()