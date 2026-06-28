from turtle import Turtle
class Ball (Turtle):
    def __init__(self): 
        super().__init__() 
        self.y_move = 10 
        self.x_move = 10
        self.shape("circle") 
        self.color("white")
        self.penup()
        self.move_speed = 0.1
    def collision (self) :
         self.y_move *= -1   
    def bounce(self) :
        self.x_move *= -1 
        self.move_speed *= 0.9   
    def mo(self):
        new_y = self.ycor() + self.y_move
        new_x = self.xcor() + self.x_move
        self.goto(new_x,new_y)  
    def hit (self) :
        self.goto(0,0)
        self.move_speed = 0.1
        self.bounce()     
      

           