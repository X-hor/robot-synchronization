import threading
import random 
import os 

class Grid :
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols= cols
        self.grid = [[None for _ in range(cols)]  for _ in range(rows)]
        self.locks = [[threading.Semaphore(1) for _ in range(cols)] for _ in range(rows)]
        self.active_robots = 0
        self.lock = threading.Lock()

    def is_empty(self, row, col) :
        return self.grid[row][col] is None
    
    def place_robot(self, robot_id, row, col) :
        """Place a robot at position (x, y) if available."""
        if self.is_empty(row, col) :
            self.grid[row][col] = robot_id
            return True
        return False
    
    def remove_robot(self, row, col) :
        """Remove a robot from position (x, y)."""
        self.grid[row][col] = None
    
    def random_empty_cell(self):
        """Find a random empty cell."""
        while True:
            x = random.randint(0, self.rows - 1)
            y = random.randint(0, self.cols - 1)
            if self.is_empty(x, y):
                return x, y

    def register_robot(self):
        with self.lock:
            self.active_robots += 1

    def unregister_robot(self):
        with self.lock:
            if self.active_robots > 0:
                self.active_robots -= 1

