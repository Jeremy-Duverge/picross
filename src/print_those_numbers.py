#!/usr/bin/env python3


import numpy as np
import sys
import matplotlib.pyplot as plt


from interface import Interface
from screenshot import Screenshot
from grid import Grid




my_interface = Interface()
my_interface.save_screenshot()
my_screenshot = Screenshot("screen.png")
my_grid = Grid(my_screenshot, without_build = True)

offset = 0

if len(sys.argv) > 1:
    offset = int(sys.argv[1])

nb_inputs_of_rows = round(my_grid._x[0]/my_grid._step_x)
for row in my_grid._rows:
    y = row._y
    for i in range(nb_inputs_of_rows):
        x = i*my_grid._step_x
        cell_to_check = np.array(my_grid._screenshot.image[y : y+my_grid._step_y, x : x+my_grid._step_x])
        cell_to_check = np.repeat(np.expand_dims(cell_to_check, axis=2),3,axis=2).shape
        cell_to_check = my_grid._screenshot.build_image_to_print(y+offset, y+my_grid._step_y-2, x+offset, x+my_grid._step_x-2)
        plt.imsave(f"images_test/img{y}_{x}_gauche.png", cell_to_check)
        #plt.imsave(f"../ressources/temp_numbers/image_{y}_{x}.png", cell_to_check)

nb_inputs_of_cols = round(my_grid._y[0]/my_grid._step_y)
for col in my_grid._columns:
    x = col._x
    for j in range(nb_inputs_of_cols):
        y = j*my_grid._step_y
        cell_to_check = np.array(my_grid._screenshot.image[y : y+my_grid._step_y, x : x+my_grid._step_x])
        cell_to_check = np.repeat(np.expand_dims(cell_to_check, axis=2),3,axis=2).shape
        cell_to_check = my_grid._screenshot.build_image_to_print(y+offset, y+my_grid._step_y-2, x+offset, x+my_grid._step_x-2)
        plt.imsave(f"images_test/img{y}_{x}_gauche.png", cell_to_check)
        #plt.imsave("../ressources/temp_numbers/image_{y}_{x}.png", cell_to_check)