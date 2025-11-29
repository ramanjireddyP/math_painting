import numpy as np
from PIL import Image
class Canvas:
    def __init__(self, width, height, color):
        self.width = width
        self.height = height
        self.color = color
        self.data=np.zeros((self.width, self.height,3) ,dtype=np.uint8)
        self.data[:]=self.color
    def make(self,image_path):
        image = Image.fromarray(self.data,"RGB")
        image.save(image_path)
class Rectangle:
    def __init__(self, x,y,width,height,color):
        self.x=x
        self.y=y
        self.width=width
        self.height=height
        self.color=color
    def draw(self,Canvas):
        Canvas.data[self.x:self.x+self.height,self.y:self.y+self.width]=self.color

class square:
    def __init__(self,x,y,side,color):
        self.x=x
        self.y=y
        self.side=side
        self.color=color
    def draw(self,Canvas):
        Canvas.data[self.x:self.x+self.side,self.y:self.y+self.side]=self.color


class execute:
    def canvas(self):
        h=int(input("enter the height of canvas : "))
        w=int(input("enter the width of canvas : "))
        color=input("enter the color of canvas either black or white : ")
        if color=="white":
            color=(255,255,255)
        else:
            color=(0,0,0)
        self.can=Canvas(w,h,color)

    def rectangle(self):
        x=int(input("enter the x position of rectangle : "))
        y=int(input("enter the y position of rectangle : "))
        height=int(input("enter the height of rectangle : "))
        width=int(input("enter the width of rectangle : "))

        red=input("enter the red value of rectangle : ")
        green=input("enter the green value of rectangle : ")
        blue=input("enter the blue value of rectangle : ")
        color=(red,green,blue)
        #color=((input("enter the color of rectangle : ")))
        r1=Rectangle(x,y,width,height,color)
        r1.draw(self.can)
    def square(self):
        x=int(input("enter the x position of square : "))
        y=int(input("enter the y position of square : "))
        side=int(input("enter the side of square : "))
        red=int(input("enter the red value  : "))
        green=int(input("enter the green value : "))
        blue=int(input("enter the blue value : "))
        color=(red,green,blue)
        #color=(input("enter the color of square : "))
        r1=square(x,y,side,color)
        r1.draw(self.can)
    def make(self,image_path):
        self.can.make(image_path)



if __name__ == "__main__":
    a=execute()
    a.canvas()
    a.rectangle()
    a.square()
    a.make("ram.png")

