class Cell:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    
    #def check_neighbours(self):
    
    

class Grid:
    def __init__(self):
        self.cells = {}
    
    def get_cell_by_xy(self, x, y):
        return self.cells.get((x, y))
