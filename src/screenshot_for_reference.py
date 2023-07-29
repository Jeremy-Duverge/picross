#!/usr/bin/env python3


import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import sys


from screenshot import Screenshot, clean_doublons
from interface import Interface


offset_x = 0
offset_y = 0

if len(sys.argv) == 2:
    offset_x = int(sys.argv[1])
    offset_y = int(sys.argv[1])
elif len(sys.argv) == 3:
    offset_x = int(sys.argv[1])
    offset_y = int(sys.argv[2])

class ScreenshotForReference(Screenshot):

    def __init__(self, some_name):
        
        self.image_name = some_name
        self.image = mpimg.imread(self.image_name)[220:1330,:,2]
        self.cut_top()
        self.cut_bottom()
        self.cut_left()
        self.cut_right()
        y = self.find_horizontal_lines()
        x = self.find_vertical_lines()
        self.purify_self()

        for i in range(len(x)-1):
            for j in range(len(y)-1):
                image = self.build_image_to_print(y[j]+offset_y, y[j+1]-2, x[i]+offset_x, x[i+1]-2)
                plt.imsave(f"images_test/img{y[j]}_{x[i]}_gauche.png", image)



my_interface = Interface()
my_interface.save_screenshot()
my_screenshot = ScreenshotForReference("screen.png")