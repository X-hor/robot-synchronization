import threading
import time
import random

class Robot(threading.Thread): 
    def __init__(self, robot_id, grid, moves_limit):
        super().__init__()
        self.robot_id = robot_id 
        self.grid = grid
        self.moves = moves_limit
        self.row, self.col = self.grid.random_empty_cell()
        self.grid.place_robot(self.robot_id, self.row, self.col)
        self.daemon = True 
        self.grid.register_robot()

    def move(self):
        # Possible directions: up, down, left, right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        dx, dy = random.choice(directions)

        new_row = self.row + dx
        new_col = self.col + dy

        # Skip move if outside grid boundaries
        if not (0 <= new_row < self.grid.rows and 0 <= new_col < self.grid.cols):
            return

        # Move to the new cell
        target_lock = self.grid.locks[new_row][new_col]

        with target_lock:
            if self.grid.is_empty(new_row, new_col):
                self.grid.remove_robot(self.row, self.col)
                self.grid.place_robot(self.robot_id, new_row, new_col)
                self.row, self.col = new_row, new_col
                time.sleep(0.2)

    def run(self) :
        while self.moves > 0 : 
            self.move()
            self.moves -= 1
            time.sleep(random.uniform(0.3, 2))
        print(f"Robot {self.robot_id} has completed its moves.")
        self.grid.remove_robot(self.row, self.col)
        self.grid.unregister_robot()