from turtle import Turtle
class Pad (Turtle):
    def __init__(self,goto): 
        super().__init__()      
        self.shape("square") 
        self.color("white")
        self.penup()
        self.shapesize(stretch_len=0.5,stretch_wid=5)
        self.goto(goto)
    def up(self) :
        new_y = self.ycor() + 20
        self.goto(self.xcor(),new_y)
    def down(self) :
        new_y = self.ycor() - 20
        self.goto(self.xcor(),new_y)