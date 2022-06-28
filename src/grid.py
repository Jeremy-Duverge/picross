#!/usr/bin/env python3


from screenshot import Screenshot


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

    def __init__(self,y):
        self._y = y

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

    def __init__(self, x):
        self._x = x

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

    def __init__(self, png_file):
        self.set_x_and_y(png_file)
        self.set_rows_and_cols()

    def set_rows_and_cols(self):
        self._rows = []
        self._columns = []
        for _, x in enumerate(self._x):
            self._columns.append(Column(x))
        for _, y in enumerate(self._y):
            self._rows.append(Row(y))
        for i, x in enumerate(self._x):
            for j, y in enumerate(self._y):
                cell = Cell(x,y)
                self._columns[i].add_cell(cell)
                self._rows[j].add_cell(cell)
            
    def __repr__(self):
        return f"_x : {self._x}\n_y : {self._y}\n"

    def set_x_and_y(self, png_file):
        my_screen = Screenshot(png_file)
        x = my_screen.find_vertical_lines()
        y = my_screen.find_horizontal_lines()
        nx = len(x) - 2
        ny = len(y) - 2
        print(nx," columns found")
        print(ny," rows found")
        if nx < 1 | ny < 1 :
            print("Invalid size of grid")
            exit(3)
        self._x = [((x[i+2]+x[i+1])/2) for i in range(nx)]
        self._y = [((y[i+2]+y[i+1])/2) for i in range(ny)]


if __name__=="__main__":
    my_grid = Grid("../ressources/screen3.png")
    print(my_grid)
    for col in my_grid._columns :
        print(col)
    for row in my_grid._rows:
        print(row)
    my_bool = True
    for i in range(len(my_grid._columns)):
        for j in range(len(my_grid._rows)):
            my_bool = (my_grid._columns[i]._cells[j] is my_grid._rows[j]._cells[i])
    print(my_bool)
