import pygame
from sudoku_generator import *
from cell import *
import copy
class board:
    def __init__(self,width, height, screen, difficulty):
        self.width = width
        self.height = height
        pygame.display.init()
        self.screen = pygame.display.set_mode(size = (self.width,self.height))
        self.difficulty = difficulty
        match self.difficulty:
            case "easy":
                self.board = generate_sudoku(9,30)
            case "medium":
                self.board = generate_sudoku(9,40)
            case "hard":
                self.board = generate_sudoku(9,50)
        self.original_copy = copy.deepcopy(self.board)
        self.cells = []
        self.selected_cell = None
        for cell_ in range(len(self.board)):
            for cell_value in range(len(self.board[cell_])):
                self.cells.append(cell(self.board[cell_][cell_value],cell_,cell_value,self.screen))
            



    def draw(self): #create the 9x9 board with lines and cells.
        self.screen.fill((0,0,0))

        for line in range(1,9):
            if line%3 == 0:
                #add the bold lines seperating the boxes
                pygame.draw.line(self.screen,(255,255,255),(self.width*(line/9),0),(self.width*(line/9),self.height),width = 3)
                pygame.draw.line(self.screen,(255,255,255),(0,self.height*(line/9)),(self.width,self.height*(line/9)),width = 3)
            else:
                #add inner, thinner lines
                pygame.draw.line(self.screen,(255,255,255),(0,self.height*(line/9)),(self.width,self.height*(line/9)),width = 1)
                pygame.draw.line(self.screen,(255,255,255),(self.width*(line/9),0),(self.width*(line/9),self.height),width = 1)
            
        for cell in self.cells:
            cell.draw()
                



    def select(self,row,col): #select the row, making it elegible for editiong.
        self.selected_cell = self.cells[(row*9)+col]

    def click(self,x,y):
        if (0 <= x < self.width) and (0 <= y < self.height):
            return (y*9//self.height,x*9//self.width)
        else:
            return None

    def clear(self): #clears the cell, player can only delete cells that they wrote in
        if self.selected_cell != None:
            self.selected_cell.set_cell_value(0)

    def sketch(self, value):
        if self.selected_cell != None:
            self.selected_cell.set_sketched_value(value)

    def place_number(self, value):
        if self.selected_cell != None:
            self.selected_cell.set_cell_value(value)

    def reset_to_original(self): #Resets all cells in the board to their original values (0 if cleared, otherwise the corresponding digit).
        for cell in range(len(self.cells)):
            self.cells[cell].set_cell_value(self.original_copy[cell//9][cell%9])
        self.update_board()
    
    def is_full(self):
        if self.find_empty() == None:
            return True
        return False
    
    def update_board(self):
        for cell in range(len(self.cells)):
            self.board[cell//9][cell%9] = self.cells[cell].value


    def find_empty(self):
        for cell in self.cells:
            if cell.value == 0:
                return (cell.row, cell.col)
        return None

    def check_board(self):
        self.update_board()
        
        #check horizontals
        for row in range(len(self.board)):
            if sorted(self.board[row]) != [1,2,3,4,5,6,7,8,9]:
                return False
            #check verticals
            col_check = []
            for vert in range(len(self.board)):
                col_check.append(self.board[vert][row])
            if sorted(col_check) != [1,2,3,4,5,6,7,8,9]:
                return False
        #check boxes
        for box_start_row in range(0,9,3):
            for box_start_col in range (0,9,3):
                box_vals = []

                for row in range(box_start_row,box_start_row + 3):
                    for col in range(box_start_col,box_start_col+3):
                        box_vals.append(self.board[row][col])
                
                if sorted(box_vals) != [1,2,3,4,5,6,7,8,9]:
                    return False
        return True
            
            
        
        
