import pygame
import random
import sys
import time


class Display : 
    def __init__(self, grid, cell_size=40):
        self.grid = grid
        self.rows = grid.rows
        self.cols = grid.cols
        self.cell_size = cell_size
        self.status_height = 100  # space for status panel


        pygame.init()
        self.width = self.cols * cell_size
        self.height = self.rows * cell_size + self.status_height
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Robot Simulation")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 22)

        self.color = (0, 0, 255)    # blue

    def draw_grid(self) :
        for row in range(self.rows) :
            for col in range(self.cols) :
                rect = pygame.Rect(
                    col * self.cell_size, 
                    row * self.cell_size, 
                    self.cell_size, 
                    self.cell_size
                )
                pygame.draw.rect(self.screen, (180, 180, 180), rect, 1)

    def draw_robots(self):
        for row in range(self.rows):
            for col in range(self.cols): 
                robot_id = self.grid.grid[row][col]
                if robot_id is not None:
                    color = self.color
                    
                    # Calculate center position of the cell
                    x = col * self.cell_size + self.cell_size // 2
                    y = row * self.cell_size + self.cell_size // 2
                    
                    # Calculate radius
                    radius = (self.cell_size - 8) // 2
                    
                    # Draw the robot body (the circle)
                    pygame.draw.circle(self.screen, color, (x, y), radius)
                    
                    # Draw white border around circle
                    pygame.draw.circle(self.screen, (255, 255, 255), (x, y), radius, 2)
                    
                    # Draw robot ID number in the center
                    font = pygame.font.Font(None, 36)  
                    text = font.render(str(robot_id), True, (255, 255, 255))  # White text
                    text_rect = text.get_rect(center=(x, y))
                    self.screen.blit(text, text_rect)
    
    def draw_status_panel(self, running=True):
            y_start = self.rows * self.cell_size
            panel_rect = pygame.Rect(0, y_start, self.width, self.status_height)
            pygame.draw.rect(self.screen, (121, 146, 217), panel_rect)

            status = "Running" if running else "Finished"
            lines = [
                f"Grid Size: {self.rows}x{self.cols}",
                f"Robots Active: {self.grid.active_robots}",
                f"Status: {status}",
            ]

            for i, line in enumerate(lines):
                text = self.font.render(line, True, (20, 20, 20))
                self.screen.blit(text, (10, y_start + 10 + i * 18))

    def update(self, running=True) : 
        for event in pygame.event.get() :
            if event.type == pygame.QUIT :
                pygame.quit()
                sys.exit()

        self.screen.fill((44, 62, 80))
        self.draw_grid()
        self.draw_robots()
        self.draw_status_panel(running)
        pygame.display.flip()
        self.clock.tick(10)
