import pygame
import math
from cell import *

height = 720
width = 1280

pygame.init()
clock = pygame.time.Clock()

CELL_SIZE = 40
MARGIN = 2
OFFSET_XY = 20
GRID_COLOR = 'darkgrey'

MINE_CHANCE = 16

FONT_SIZE = 24
myFont = pygame.font.SysFont("Courier New", FONT_SIZE, bold=True)


numbers = {
    '1': myFont.render('1', 1, 'blue'),
    '2': myFont.render('2', 1, 'green'),
    '3': myFont.render('3', 1, 'red'),
    '4': myFont.render('4', 1, 'darkblue'),
    '5': myFont.render('5', 1, 'maroon'),
    '6': myFont.render('6', 1, 'cyan'),
    '7': myFont.render('7', 1, 'black'),
    '8': myFont.render('8', 1, 'grey'),
    'flag': myFont.render('f', 1, 'black'),
    'mine': myFont.render('X', 1, 'black'),
}


class GameManager:
    def __init__(self):
        self.grid = Grid()
        self.grid.lost = False
        self.screen = pygame.display.set_mode((width, height))
        self.screen.fill('grey')
        self.make_grid(self.screen, *self.screen.get_size())
        self.grid.update_values()


    def make_grid(self, screen: pygame.Surface,
                  width: int,
                  height: int,
                  cell_size: int = CELL_SIZE,
                  margin: int = MARGIN):
        cols = math.floor((width - OFFSET_XY * 2) / (cell_size + margin))
        rows = math.floor((height - OFFSET_XY * 2) / (cell_size + margin))


        for row in range(rows):
            y = OFFSET_XY + row * (cell_size + margin)


            for col in range(cols):
                x = OFFSET_XY + col * (cell_size + margin)

                rect = pygame.Rect(x, y, cell_size, cell_size)
                self.grid.cells[(row, col)] = Cell(row, col, MINE_CHANCE, rect)


    def draw(self):
        for _, cell in self.grid.cells.items():
            color = 'lightgrey' if cell.is_revealed else 'darkgrey'
            pygame.draw.rect(self.screen, color, cell.tile, width=0)

            if cell.is_revealed:
                if cell.is_mine:
                    self.screen.blit(numbers['mine'],
                                     (cell.tile.x + FONT_SIZE / 2 + 1, cell.tile.y + FONT_SIZE / 3))
                elif cell.value > 0:
                    self.screen.blit(numbers[str(cell.value)],
                                     (cell.tile.x + FONT_SIZE / 2 + 1, cell.tile.y + FONT_SIZE / 3))
            elif cell.is_flagged:
                self.screen.blit(numbers['flag'],
                                 (cell.tile.x + FONT_SIZE / 2 + 1, cell.tile.y + FONT_SIZE / 3))


def main():
    running = True
    game_manager = GameManager()
    game_manager.grid.update_values()
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and not game_manager.grid.lost:
                for _, cell in game_manager.grid.cells.items():
                    if cell.tile.collidepoint(event.pos):
                        if event.button == 1:
                            cell.update()
                        if event.button == 3:
                            if not cell.is_revealed:
                                cell.is_flagged = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_manager.__init__()

        # RENDER YOUR GAME HERE
        game_manager.draw()

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60



    pygame.quit()


if __name__ == '__main__':
    main()
