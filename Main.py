import turtle as t
import random

colors = ["red", "green", "blue", "yellow", "purple", "CornflowerBlue", "wheat", "SlateGray","SeaGreen", "IndianRed"]
# turtle = Turtle()
# turtle.shape('turtle')
# turtle.color('red')
# def draw_shape(num_sides):
#     angle = 360 / num_sides
#     for _ in range(num_sides):
#         turtle.forward(100)
#         turtle.right(angle)
# for shape in range(3,11):
#     turtle.color(random.choice(colors))
#     draw_shape(shape)

turtle = t.Turtle()
t.colormode(255)
turtle.shape('turtle')

def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = (r, g, b)
    return color


# direction = [0,90,180,270]
# turtle.pensize(15)
turtle.speed("fastest")
#
# for i in range(200):
#     turtle.color(random.choice(colors))
#     turtle.pencolor(color())
    # turtle.forward(30
    # turtle.setheading(random.choice(direction))

def draw_spirograph(size_of_gap):

    for _ in range(int(360 / size_of_gap)):

        turtle.color(random_color())
        turtle.circle(100)
        turtle.setheading(turtle.heading()+size_of_gap)

draw_spirograph(5)


