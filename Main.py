import pgzrun
from random import randint

WIDTH = 300
HEIGHT = 300
TITLE = "Increasing squares"

def draw():
    screen.clear()
    screen.fill("black")
    r = randint(10, 255)
    g = randint(10, 255)
    b = randint(10,255)

    width = 300
    height = 100

    for i in range(8):
        rect = Rect((0,0),(width,height))
        rect.center = (150,150)
        screen.draw.rect(rect,(r,g,b))

        height += 10
        width -= 10

pgzrun.go()
