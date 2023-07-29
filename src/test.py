#!/usr/bin/env python3

import matplotlib.pyplot as plt


from grid import Grid
from screenshot import Screenshot
from number_recognizer import NumberRecognizer


def test_screenshot(file_list):

    for my_file in file_list:

        my_screenshot = Screenshot(my_file)

        assert len(my_screenshot.image) == my_screenshot.y_max
        assert len(my_screenshot.image[0]) == my_screenshot.x_max

        plt.imshow(my_screenshot.build_image_to_print())
        plt.show()


def test_grid(file_list):

    for my_file in file_list:

        my_screenshot = Screenshot(my_file)
        my_grid = Grid(my_screenshot)

        assert len(my_grid._rows) == len(my_grid._y)
        assert len(my_grid._columns) == len(my_grid._x)

        for row in my_grid._rows:
            assert len(row._cells) == len(my_grid._columns)
        for i, col in enumerate(my_grid._columns):
            assert len(col._cells) == len(my_grid._rows)
            for j, row in enumerate(my_grid._rows):
                assert col._cells[j] is row._cells[i]

def test_get_numbers(file_list):

    my_file = file_list
    my_screenshot = Screenshot(my_file)
    my_grid = Grid(my_screenshot)
    my_grid.find_input_numbers()

def test_number_recognizer():
    file = "/home/jeremy/Jeux/Picross/Mon_automate_en_python//ressources/screen2.png"
    my_screenshot = Screenshot(file)
    my_grid = Grid(my_screenshot)
    my_grid.find_input_numbers()
    print([row._inputs for row in my_grid._rows],'\n')
    print([col._inputs for col in my_grid._columns])



if __name__=="__main__":

    file_list = [f"/home/jeremy/Jeux/Picross/Mon_automate_en_python//ressources/screen{i}.png" for i in range(1,4)]
    
    #test_screenshot(file_list)
    #test_grid(file_list)
    #test_get_numbers(file_list[1])
    test_number_recognizer()