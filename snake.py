"""Snake entity: movement, growth, and collision."""

from collections import deque

from config import GRID_HEIGHT, GRID_WIDTH, GRID_SIZE


class Snake:
    def __init__(self):
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        self.body = deque([(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)])
        self.direction = (1, 0)
        self.pending_direction = (1, 0)
        self.grow_pending = 0

    def set_direction(self, direction):
        dx, dy = direction
        cur_dx, cur_dy = self.direction
        if (dx, dy) != (-cur_dx, -cur_dy):
            self.pending_direction = direction

    def move(self):
        self.direction = self.pending_direction
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        new_head = ((head_x + dx) % GRID_WIDTH, (head_y + dy) % GRID_HEIGHT)

        self.body.appendleft(new_head)
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()

    def grow(self, amount=1):
        self.grow_pending += amount

    def hits_self(self):
        head = self.body[0]
        return head in list(self.body)[1:]

    def draw(self, canvas, head_color, body_color):
        for index, (x, y) in enumerate(self.body):
            x1 = x * GRID_SIZE
            y1 = y * GRID_SIZE
            x2 = x1 + GRID_SIZE
            y2 = y1 + GRID_SIZE
            color = head_color if index == 0 else body_color
            canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")
