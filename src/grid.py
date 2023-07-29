#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt


from screenshot import Screenshot
from number_recognizer import NumberRecognizer


class Cell:

    _x = 0
    _y = 0
    _final_state = None

    def __init__(self, x, y):
        self._x = x
        self._y = y

    def __repr__(self):
        return f"Cell    x : {self._x}     _y : {self._y}      final_state : {self._final_state}"

class Row:

    _y = 0
    _cells = None
    _inputs = None
    possible_configurations = None

    def __init__(self,y):
        self._y = y
        self._inputs = []
        self.possible_configurations = []

    def add_cell(self, cell):
        if self._cells is None :
            self._cells = []
        self._cells.append(cell)

    def __repr__(self):
        return f"Row.      _y = {self._y}   Number of cells : {len(self._cells)} "

class Column:

    _x = 0
    _cells = None
    _inputs = None
    possible_configurations = None

    def __init__(self, x):
        self._x = x
        self._inputs = []
        self.possible_configurations = []

    def add_cell(self, cell):
        if self._cells is None :
            self._cells = []
        self._cells.append(cell)

    def __repr__(self):
        return f"Column.   _x = {self._x}   Number of cells : {len(self._cells)} "
        
class Grid:

    _rows = None
    _columns = None
    _x = None
    _y = None
    _step_x = 0
    _step_y = 0
    _screenshot = None

    def __init__(self, png_file, without_build=False):
        self.set_x_and_y(png_file)
        png_file.purify_self()
        self.set_rows_and_cols()
        if not without_build:
            self.find_input_numbers()
            print([row._inputs for row in self._rows],'\n')
            print([col._inputs for col in self._columns])

    def set_rows_and_cols(self):
        self._rows = []
        self._columns = []
        for x in self._x:
            self._columns.append(Column(x))
        for y in self._y:
            self._rows.append(Row(y))
        for i, x in enumerate(self._x):
            for j, y in enumerate(self._y):
                cell = Cell(x+.5*self._step_x+self._screenshot.x_offset, y+.5*self._step_y+self._screenshot.y_offset)
                self._columns[i].add_cell(cell)
                self._rows[j].add_cell(cell)
            
    def __repr__(self):
        return f"_x : {self._x}\n_y : {self._y}\n"

    def set_x_and_y(self, my_screen):
        assert isinstance(my_screen, Screenshot)
        self._screenshot = my_screen
        self._x = np.array(my_screen.find_vertical_lines())[1:-1]
        self._y = np.array(my_screen.find_horizontal_lines())[1:-1]
        nx = self._x.size
        ny = self._y.size
        print(nx," columns found")
        print(ny," rows found")
        if nx < 10 | ny < 10 :
            print("Invalid size of grid")
            exit(3)
        self._step_x = round((self._x[-1]-self._x[0])/(nx-1))
        self._step_y = round((self._y[-1]-self._y[0])/(ny-1))

    def find_input_numbers(self):
        if self._columns[0]._inputs:
            return
        if self._rows[0]._inputs:
            return
        number_recognizer = NumberRecognizer()
        nb_inputs_of_rows = round(self._x[0]/self._step_x)
        for row in self._rows:
            y = row._y
            for i in range(nb_inputs_of_rows):
                x = i*self._step_x
                cell_to_check = np.array(self._screenshot.image[y+2 : y+self._step_y-2, x+2 : x+self._step_x-2])
                number = number_recognizer.recognize_this_number(Screenshot.purify(cell_to_check))
                if number:
                    row._inputs.append(number)
        nb_inputs_of_cols = round(self._y[0]/self._step_y)
        for col in self._columns:
            x = col._x
            for j in range(nb_inputs_of_cols):
                y = j*self._step_y
                cell_to_check = np.array(self._screenshot.image[y+2 : y+self._step_y-2, x+2 : x+self._step_x-2])
                number = number_recognizer.recognize_this_number(Screenshot.purify(cell_to_check))
                if number:
                    col._inputs.append(number)

    def get_final_cells_to_tap(self):
        x = []
        y = []
        for row in self._rows:
            for cell in row._cells:
                if cell._final_state:
                    x.append(cell._x + self._screenshot.x_offset)
                    y.append(cell._y + self._screenshot.y_offset)
        return x, y

if __name__=="__main__":
    my_screenshot = Screenshot("../ressources/screen3.png")
    my_grid = Grid(my_screenshot)
    print(my_grid)
