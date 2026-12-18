#Simple program designed to help the user train for tennis balls near the net. The user could cast this screen to a TV and practice quick rotations of the racket.
import turtle
import random
import time

image = "tennisBall.jpeg"
ball = turtle.Turtle()
ball.speed(70)
ball.penup()
picture=turtle.Screen()
picture.addshape(image)
ball.shape(image)
for i in range(1000):
  ball.goto(random.randint(-200,200),random.randint(-200,200))
  time.sleep(2.5 )
