import pygame
from sudoku_generator import *
class cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = 0
        self.generated = value != 0

    def set_cell_value(self, value):
        if not self.generated:
            self.value = value
            self.sketched_value = 0

    def set_sketched_value(self, value):
        if not self.generated:
            self.sketched_value = value

    def draw(self):
        width, height = self.screen.get_size()
        #actual values
        if self.value != 0:
            font = pygame.font.SysFont("Arial", 36)
            text_surface = font.render(f"{self.value}",True, (255,255,255))   
            center = (width * (self.col + 0.5) / 9, height * (self.row + 0.5) / 9)
            text_rect = text_surface.get_rect(center=center)
            self.screen.blit(text_surface, text_rect)
        #sketched numbers
        if self.sketched_value != 0:
            font = pygame.font.SysFont("Arial", 18)
            text = font.render(str(self.sketched_value), True, (180, 180, 180))
            rect = text.get_rect(topleft=(self.col*(width/9) + 4, self.row*(height/9) + 4))
            self.screen.blit(text, rect)
