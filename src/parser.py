#!/usr/bin/env python3

import matplotlib.pyplot as plt
import matplotlib.image as mpimg


class screenshot:

    image_name = ""
    image = None

    x_offset = 0
    y_offset = 220

    x_max = 720
    y_max = 1110


    def __init__(self, some_name):
        self.image_name = some_name
        self.image = mpimg.imread(self.image_name)[220:1330,:,2]
        self.cut_top()
        self.cut_bottom()
        self.cut_left()
        self.cut_right()

    def cut_top(self):
        y=0
        while (True):
            if (y>=self.y_max):
                print("Cannot find horizontal black line during top cutting")
                exit(2)
            moyenne = 0
            for x in range(self.x_max):
                moyenne += self.image[y,x]/self.x_max
            if (moyenne<0.3):
                self.y_offset+=y
                self.y_max -= y
                self.image = self.image[y:,:]
                print("Top horizontal line found :   y = ", self.y_offset)
                return
            y+=1

    def cut_bottom(self):
        y=self.y_max
        while (True):
            y-=1
            if (y<0):
                print("Cannot find horizontal black line during bottom cutting")
                exit(2)
            moyenne = 0
            for x in range(self.x_max):
                moyenne += self.image[y,x]/self.x_max
            if (moyenne<0.3):
                self.y_max = y
                self.image = self.image[:y,:]
                print("Bottom horizontal line found :   y = ", y+self.y_offset)
                return

    def cut_left(self):
        x=0
        while (True):
            if (x>=self.x_max):
                print("Cannot find vertical black line during left cutting")
                exit(2)
            moyenne = 0
            for y in range(self.y_max):
                moyenne += self.image[y,x]/self.y_max
            if (moyenne<0.3):
                self.x_offset+=x
                self.x_max -= x
                self.image = self.image[:,x:]
                print("Left vertical line found :   x = ", self.x_offset)
                return
            x+=1

    def cut_right(self):
        x=self.x_max
        while (True):
            x-=1
            if (x<0):
                print("Cannot find vertical black line during right cutting")
                exit(2)
            moyenne = 0
            for y in range(self.y_max):
                moyenne += self.image[y,x]/self.y_max
            if (moyenne<0.3):
                self.x_max = x
                self.image = self.image[:,:x]
                print("Right vertical line found :   x = ", x+self.x_offset)
                return
        


if __name__=="__main__":
    import sys
    coucou=screenshot(sys.argv[1])
    print(len(coucou.image), len(coucou.image[0]))
    plt.imshow(coucou.image)
    plt.show()