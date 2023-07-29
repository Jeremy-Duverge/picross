#!/usr/bin/env python3


from copy import deepcopy


from interface import Interface
from grid import Grid, Column, Row, Cell


class Solver:

    grid = None
    still_work_to_do = True
    device = None

    def __init__(self, grid, device):
        self.grid = grid
        self.get_all_possible_configurations()
        something_changed = True
        self.device = device
        while (self.still_work_to_do & something_changed):
            something_changed = self.one_round_over_grid()
    
    def get_all_possible_configurations(self):
        for row in self.grid._rows:
            configuration = self.make_first_configuration(row)
            row.possible_configurations.append(deepcopy(configuration))
            last_configuration = self.make_last_configuration(row)
            while configuration != last_configuration:
                self.get_next_configuration(row, configuration)
                row.possible_configurations.append(deepcopy(configuration))
        for col in self.grid._columns:
            configuration = self.make_first_configuration(col)
            col.possible_configurations.append(deepcopy(configuration))
            last_configuration = self.make_last_configuration(col)
            while configuration != last_configuration:
                self.get_next_configuration(col, configuration)
                col.possible_configurations.append(deepcopy(configuration))

    def one_round_over_grid(self):
        self.still_work_to_do = False
        one_cell_has_changed = False
        for row in self.grid._rows:
            one_cell_has_changed = (self.solve_one_line(row) | one_cell_has_changed)
        for col in self.grid._columns:
            one_cell_has_changed = (self.solve_one_line(col) | one_cell_has_changed)
        if not one_cell_has_changed:
            print("We looped over the grid and coun't find any more cells")
            return False
        return True

    def solve_one_line(self, line):
        one_cell_has_changed = False
        self.remove_wrong_configurations(line)
        possible_true, possible_false = self.get_cells_new_state(line)
        for i, cell in enumerate(line._cells):
            if cell._final_state is not None:
                continue
            if possible_true[i]:
                if possible_false[i]:
                    self.still_work_to_do = True
                    continue
                one_cell_has_changed = True
                cell._final_state = True
                if self.device:
                    self.device.shell(f"input touchscreen tap {cell._x} {cell._y}")
            elif possible_false[i]:
                one_cell_has_changed = True
                cell._final_state = False
        return one_cell_has_changed

    def remove_wrong_configurations(self, line):
        for configuration in reversed(line.possible_configurations):
            if not self.is_correct_configuration(line, configuration):
                line.possible_configurations.remove(configuration)
    
    def get_cells_new_state(self, line):
        nb_cells = len(line._cells)
        cells_can_be_true = [None]*nb_cells
        cells_can_be_false = [None]*nb_cells
        initial_unknown_cells = list(range(nb_cells))
        # cells already determined
        for i, cell in enumerate(line._cells):
            if cell._final_state == True :
                cells_can_be_false[i] = False
                cells_can_be_true[i] = True
                initial_unknown_cells.remove(i)
            elif cell._final_state == False:
                cells_can_be_true[i] = False
                cells_can_be_false[i] = True
                initial_unknown_cells.remove(i)
        # setting possible states to cells, according to possible configurations
        for configuration in line.possible_configurations:
            unknown_cells = deepcopy(initial_unknown_cells)
            for i, segment in enumerate(configuration):
                for elem in range(line._inputs[i]):
                    cells_can_be_true[segment+elem] = True
                    if (segment+elem) in unknown_cells:
                        unknown_cells.remove(segment+elem)
            for cell in unknown_cells:
                cells_can_be_false[cell] = True
        return cells_can_be_true, cells_can_be_false
        

    def is_correct_configuration(self, line, configuration):
        cells = list(range(len(line._cells)))
        for i, segment in enumerate(configuration):
            for elem in range(line._inputs[i]):
                if line._cells[segment+elem]._final_state == False: # can also be None
                    return False
                cells.remove(segment+elem)
        for cell in cells:
            if line._cells[cell]._final_state == True:
                return False
        return True
    
    def make_first_configuration(self, line):
        configuration = []
        index = 0
        for input in line._inputs:
            configuration.append(index)
            index += input + 1
        return configuration

    def make_last_configuration(self, line):
        configuration = []
        index = len(line._cells) + 1
        for input in reversed(line._inputs):
            index -= input + 1
            configuration = [index] + configuration
        return configuration

    def get_next_configuration(self, line, configuration):
        nb_config = len(configuration)
        for i in reversed(range(nb_config)):
            success = self.try_to_push(line, configuration, i)
            if success:
                for j in range(i+1,nb_config):
                    configuration[j] = configuration[j-1]+1+line._inputs[j-1]
                return

    def try_to_push(self, line, configuration, i):
        if (i+1) == len(configuration):
            if configuration[i]+line._inputs[i] == len(line._cells):
                return False
            else:
                configuration[i] += 1
                return True
        if configuration[i]+1+line._inputs[i] == configuration[i+1]:
            return False
        else:
            configuration[i] += 1
            return True


if __name__=="__main__":

    from screenshot import Screenshot

    file = "/home/jeremy/Jeux/Picross/Mon_automate_en_python//ressources/screen1.png"
    my_screenshot = Screenshot(file)
    my_grid = Grid(my_screenshot)
    my_solver = Solver(my_grid)

    for row in my_grid._rows:
        print([int(cell._final_state) for cell in row._cells])

