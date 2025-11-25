from robot import Robot
from grid import Grid
from display import Display
import threading
import pygame
import random
import time 
import sys

if __name__ == "__main__" :
    
    # Create a grid 
    grid = Grid(12, 12)

    # Create robots
    robots_number = random.randint(6, 8)
    robots = [Robot(i+1, grid, random.randint(9, 15)) for i in range(robots_number)]
    display = Display(grid)


    print("Robots number is : ", robots_number)
    # Start all robot threads 
    for r in robots :
        print(f"Robot {r.robot_id} will make {r.moves} moves.")
        r.start()

    while any (r.is_alive() for r in robots) :
        display.update(running=True)
        time.sleep(0.2)
        


    display.update(running=False)
    print("All robots have finished moving.")

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()