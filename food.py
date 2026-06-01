"""Food entity: random placement and rendering."""

import random

from config import GRID_HEIGHT, GRID_SIZE, GRID_WIDTH


class Food:
    def __init__(self):
        self.position = (0, 0)
        self.respawn([])

    def respawn(self, snake_body):
        occupied = set(snake_body)
        free_cells = [
            (x, y)
            for x in range(GRID_WIDTH)
            for y in range(GRID_HEIGHT)
            if (x, y) not in occupied
        ]
        self.position = random.choice(free_cells)

    def draw(self, canvas, color, inner_color):
        x, y = self.position
        x1 = x * GRID_SIZE
        y1 = y * GRID_SIZE
        x2 = x1 + GRID_SIZE
        y2 = y1 + GRID_SIZE
        canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
        canvas.create_rectangle(x1 + 3, y1 + 3, x2 - 3, y2 - 3, fill=inner_color, outline="")
