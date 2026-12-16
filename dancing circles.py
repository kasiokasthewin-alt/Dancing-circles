import turtle
import random
bg=("black")
import time
turtle.colormode(255)

screen=turtle.Screen()
goal=turtle.Turtle()

goal.penup()
def makecircle():
    X=random.randint(-100,100)
    Y=random.randint(-100,100)
    goal.goto(X,Y)
    goal.pendown()
    
    
    R=random.randint(0,255)
    G=random.randint(0,255)
    B=random.randint(0,255)
    
    goal.color(R,G,B)
    goal.width("4")
    goal.begin_fill()
    goal.pendown()
    goal.circle(60)
    goal.penup()
    goal.end_fill()
  
delay=0.8

start_time=time.time()
for i in range(10):
    makecircle()

    time.sleep(delay)
    goal.clear()
screen.mainloop()

