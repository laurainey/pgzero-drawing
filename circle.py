import pgzrun
from random import randint

HEIGHT = 500
WIDTH  = 600
TITLE = "Circle increase"
CENTER_X = 300
CENTER_Y = 250

def draw():
    screen.clear()
    screen.fill("Black")
    r = randint(10, 255)
    g = randint(10,255)
    b = randint(10, 255)
 
    radius = 50
  

    for i in range(10):  
      screen.draw.circle((CENTER_X,CENTER_Y),radius,(r,g,b))

      radius += 10

pgzrun.go()