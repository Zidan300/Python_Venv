import turtle
import random
import time

t = turtle.Turtle()
screen = turtle.Screen()
screen.bgcolor("black")
t.speed(0)
t.width(2)

colors = ["red", "yellow", "pink", "purple", "cyan", "orange"]

def draw_petal(size):
    for _ in range(2):
        t.circle(size, 60)
        t.left(120)

def grow_flower():
    size = 10
    for layer in range(30):
        t.color(random.choice(colors))
        for _ in range(12):
            draw_petal(size)
            t.left(30)
        size += 5
        t.right(10)
        screen.update()
        time.sleep(0.05)

def draw_stem():
    t.penup()
    t.goto(0, -200)
    t.setheading(90)
    t.pendown()
    t.color("green")
    t.width(5)
    for _ in range(100):
        t.forward(2)
        if random.random() > 0.9:
            t.right(30)
            t.forward(10)
            t.backward(10)
            t.left(30)

t.hideturtle()
screen.tracer(0)

draw_stem()
t.penup()
t.goto(0, 0)
t.setheading(0)
t.pendown()

grow_flower()

screen.mainloop() 
