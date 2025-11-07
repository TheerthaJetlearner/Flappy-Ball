import pgzrun, random
HEIGHT = 400
WIDTH = 400

r = random.randint(0,255)
g = random.randint(0,255)
b = random.randint(0,255)

clr = (r,g,b)

class Ball():

    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.vx = 40
        self.vy = 67
        self.radius = 30

    def draw(self):
        pos = (self.x,self.y)
        screen.draw.filled_circle(pos,self.radius,clr)

ball = Ball(60,80)

def draw():
    screen.fill("black")
    ball.draw()

pgzrun.go()
