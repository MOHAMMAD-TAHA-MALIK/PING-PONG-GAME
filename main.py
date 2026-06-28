from turtle import Screen 
from pad import Pad
import time
from ball import Ball
from scoreboard import ScoreBoard
score = ScoreBoard()
screen = Screen()
screen.setup(height=560,width=800)
screen.bgcolor("black")
screen.title("PONG GAME")
screen.tracer(0)



l_pad = Pad((-375,0))
r_pad = Pad((375,0))
ball = Ball()

screen.listen()
screen.onkey(fun=r_pad.up,key="Up")
screen.onkey(fun=r_pad.down,key="Down")
screen.onkey(fun=l_pad.up,key="w")
screen.onkey(fun=l_pad.down,key="s")

game_on = True

while game_on :
    screen.update()
    time.sleep(ball.move_speed)
    ball.mo()
    if ball.ycor() > 250 or ball.ycor() < -250 :
        ball.collision()
    if ball.distance(r_pad) < 50 and ball.xcor() > 310 or ball.distance(l_pad) < 50 and ball.xcor() < -310 :
        ball.bounce()
        
    if ball.xcor() > 370 :
        ball.hit()
        score.l_point()
    if ball.xcor() < -360 :
        ball.hit()
        score.r_point()

screen.exitonclick()