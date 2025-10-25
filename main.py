import pygame
import math
from cell import *

height = 720
width = 1280

pygame.init()
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()


CELL_SIZE=40
MARGIN=5
OFFSET_XY = 20
GRID_COLOR = 'grey'

grid = Grid()


def make_grid(screen: pygame.Surface,
              width: int,
              height: int,
              cell_size: int = CELL_SIZE,
              margin: int = MARGIN):

    cols   = math.floor((width  - OFFSET_XY*2) / (cell_size + margin))
    rows   = math.floor((height - OFFSET_XY*2) / (cell_size + margin))

    #grid = []                     

    for row in range(rows):
        y = OFFSET_XY + row*(cell_size + margin)
        #current_row = []

        for col in range(cols):
            x = OFFSET_XY + col*(cell_size + margin)

            rect = pygame.Rect(x, y, cell_size, cell_size)
            #current_row.append(rect)
            
            grid.cells[(row, col)] = Cell(row, col)

            # Draw the cell (outline only – change `0` to a thickness if you want a solid fill)
            pygame.draw.rect(screen, GRID_COLOR, rect, width=1)

        #grid.append(current_row)

    #return grid


def play():
    grid = make_grid(screen, *screen.get_size())


    

def main():
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("white")

        # RENDER YOUR GAME HERE
        play()

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()
  
  

  
if __name__ == '__main__':
    main()
