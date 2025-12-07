import turtle

t = turtle.Turtle()
scr = turtle.Screen()
t.speed(3)

scr.bgcolor("#000000")
t.pencolor("#FFB6C1")

# creating a function that will make a square
def move_square():
    for _ in range(4):
        t.forward(100)
        t.right(90)
        t.forward(100)
        turtle.done()


if __name__ == '__main__':
    move_square()

