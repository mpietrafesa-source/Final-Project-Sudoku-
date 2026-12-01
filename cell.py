import pygame
from sudoku_generator import *
class cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen
        self.sketched_value = value

    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        font = pygame.font.SysFont("Arial", 36)
        text_surface = font.render(f"{self.sketched_value}",true, (255,255,255))
        width, height = self.screen.get_size()
        text_rect = text_surface.get_rect(center=(width*(self.col/3),height*(self.row/3)))
        self.screen.blit(text_surface, text_rect)
        pygame.display.flip()
