import random

from threading import Lock, Thread
from main import GameManager

import pygame.draw


class SingletonMeta(type):
    """
    This is a thread-safe implementation of Singleton.
    """

    _instances = {}

    _lock: Lock = Lock()
    """
    We now have a lock object that will be used to synchronize threads during
    first access to the Singleton.
    """

    def __call__(cls, *args, **kwargs):
        """
        Possible changes to the value of the `__init__` argument do not affect
        the returned instance.
        """
        # Now, imagine that the program has just been launched. Since there's no
        # Singleton instance yet, multiple threads can simultaneously pass the
        # previous conditional and reach this point almost at the same time. The
        # first of them will acquire lock and will proceed further, while the
        # rest will wait here.
        with cls._lock:
            # The first thread to acquire the lock, reaches this conditional,
            # goes inside and creates the Singleton instance. Once it leaves the
            # lock block, a thread that might have been waiting for the lock
            # release may then enter this section. But since the Singleton field
            # is already initialized, the thread won't create a new object.
            if cls not in cls._instances:
                instance = super().__call__(*args, **kwargs)
                cls._instances[cls] = instance
        return cls._instances[cls]


class Cell:
    def __init__(self, x, y, chance, tile):
        self.x = x
        self.y = y
        self.value = None
        self.is_mine = random.randrange(100) < chance
        self.is_revealed = False
        self.is_flagged = False

        self.tile = tile


    def update_value(self):
        value = 0
        for neighbour in self.get_neighbours():
            if neighbour.is_mine:
                value += 1
        self.value = value

    def get_neighbours(self):
        neighbours = []
        for i in range(-1, 2):
            for j in range(-1, 2):
                if (neighbour := get_cell_by_xy(self.x + i, self.y + j)) and not (i == 0 and j == 0):
                    neighbours.append(neighbour)
        return neighbours

    # def get_neighbours(self):
    #     neighbours = []
    #     for i in range(-1, 2):
    #         for j in range(-1, 2):
    #             if (neighbour := get_cell_by_xy(self.x + i, self.y + j)) and not (i == 0 and j == 0) and (i == 0 or j == 0):
    #                 neighbours.append(neighbour)
    #     return neighbours


    def update(self):
        if not self.is_revealed:
            self.is_revealed = True
            self.is_flagged = False
            if self.is_mine:
                for _, cell in Grid().cells.items():
                    if cell.is_mine:
                        cell.is_revealed = True
                Grid().lost = True
            elif self.value == 0:
                for neighbour in self.get_neighbours():
                    neighbour.update()



class Grid(metaclass=SingletonMeta):
    def __init__(self):
        self.cells = {}
        self.instance = self
        self.lost = False

    def update_values(self):
        for _, cell in self.cells.items():
            cell.update_value()


def get_cell_by_xy(x, y):
    return Grid().cells.get((x, y))
