#!/usr/bin/env python3


from interface import Interface
from screenshot import Screenshot
from grid import Grid
from solver import Solver



my_interface = Interface()
my_device = my_interface.device
my_interface.save_screenshot()
my_screenshot = Screenshot("/home/jeremy/Jeux/Picross/Mon_automate_en_python/src/screen.png")
my_grid = Grid(my_screenshot)
my_solver = Solver(my_grid, my_device)