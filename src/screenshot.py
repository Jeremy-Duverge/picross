#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from PIL import Image, ImageFilter


class Screenshot:

    image_name = ""
    image = None

    x_offset = 0
    y_offset = 220

    x_max = 720
    y_max = 1110


    def __init__(self, some_name):
        self.image_name = some_name
        self.image = mpimg.imread(self.image_name)#[220:1331,:]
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

    @staticmethod
    def purify(image):
        new_image = np.zeros(np.shape(image))
        for j, y in enumerate(image):
            for i, x in enumerate(y):
                if x > 0.5:
                    new_image[j,i] = 1.
                else:
                    new_image[j,i] = 0.
        return new_image

    def purify_self(self):
        self.image = Screenshot.purify(self.image)

    def find_horizontal_lines(self):
        y_of_lines = []
        for y in range(self.y_max):
            all_black = True
            for x in range(self.x_max):
                if self.image[y,x]>0.7:
                    all_black = False
                    break
            if all_black:
                y_of_lines.append(y)
        return clean_doublons(y_of_lines)

    def find_vertical_lines(self):
        x_of_lines = []
        for x in range(self.x_max):
            all_black = True
            for y in range(self.y_max):
                if self.image[y,x]>0.7:
                    all_black = False
                    break
            if all_black :
                x_of_lines.append(x)
        return clean_doublons(x_of_lines)

    def build_image_to_print(self, y1=0, y2=0, x1=0, x2=0):
        if  not x2:
            x2 = len(self.image[0])
        if not y2:
            y2 = len(self.image)
        x_len = x2-x1
        y_len = y2-y1
        new_image = np.zeros([y_len, x_len, 3])
        for i in range(x_len):
            for j in range(y_len):
                for k in range(3):
                    new_image[j,i,k] = self.image[j+y1,i+x1]
        return new_image

def clean_doublons(tab):
    j = 0  ;  i = 0
    new_tab = []
    while i < len(tab)-1:
        if tab[i+1] > tab[i] + 1:
            new_tab.append(tab[(i+j)//2])
            j = i+1
        i += 1
    new_tab.append(tab[(i+j)//2])
    return new_tab


if __name__=="__main__":
    import sys
    if len(sys.argv) != 2 :
        print("Usage : ", sys.argv[0], " screenshot.png")
        exit()
    my_screen=Screenshot(sys.argv[1])
    plt.imshow(my_screen.build_image_to_print())
    plt.show()