import pygame
from sudoku_generator import *
from cell import *
class board:
    def __init__(self,width, height, screen, difficulty):
        self.width = width
        self.height = height
        pygame.display.init()
        self.screen = pygame.display.set_mode(size = (self.width,self.height))
        self.difficulty = difficulty

    def draw(self): #create the 9x9 board with lines and cells.
        self.screen.fill((255,255,255))
        
        for cell in range(1,self.width*self.height-1):
            ...

        for line in range(1,4):
            pygame.draw.line(self.screen,(0,0,0),(self.width*(line/3),0),(self.width*(line/3),self.height))
            pygame.draw.line(self.screen,(0,0,0),(0,self.height*(line/3)), (self.width,self.height*(line/3)))
            #add the lines for the inner cells
        pygame.display.flip()


    def select(self,row,col): #select the row, making it elegible for editiong.
        ...

    def click(self,x,y):
        ...

    def clear(self): #clears the cell, player can only delete cells that they wrote in
        ...

    def sketch(self, value):
        ...

    def place_number(self, value):
        ...

    def reset_to_original(self): #Resets all cells in the board to their original values (0 if cleared, otherwise the corresponding digit).
        ...
    
    def is_full(self):
        ...
    
    def update_board(self):
        ...

    def find_empty(self):
        ...

    def check_board(self):
        ...