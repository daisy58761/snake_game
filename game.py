"""Main game loop and state management."""

import tkinter as tk
from tkinter import font

from config import (
    COLOR_BACKGROUND,
    COLOR_FOOD,
    COLOR_FOOD_INNER,
    COLOR_GRID,
    COLOR_SNAKE_BODY,
    COLOR_SNAKE_HEAD,
    COLOR_TEXT,
    GRID_HEIGHT,
    GRID_SIZE,
    GRID_WIDTH,
    TICK_MS,
    TITLE,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from food import Food
from snake import Snake


class Game:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(TITLE)
        self.root.resizable(False, False)
        self.root.protocol("WM_DELETE_WINDOW", self.quit)

        self.score_label = tk.Label(
            self.root,
            text="Score: 0",
            font=("Consolas", 14),
            fg=COLOR_TEXT,
            bg=COLOR_BACKGROUND,
            anchor="w",
            padx=10,
            pady=6,
        )
        self.score_label.pack(fill="x")

        self.canvas = tk.Canvas(
            self.root,
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
            bg=COLOR_BACKGROUND,
            highlightthickness=0,
        )
        self.canvas.pack()

        self.big_font = font.Font(family="Consolas", size=20, weight="bold")
        self.font = font.Font(family="Consolas", size=14)

        self.root.bind("<Key>", self.on_key)
        self.running = True
        self.reset()
        self.tick()

    def reset(self):
        self.snake = Snake()
        self.food = Food()
        self.food.respawn(self.snake.body)
        self.score = 0
        self.game_over = False
        self.update_score_label()

    def quit(self):
        self.running = False
        self.root.destroy()

    def on_key(self, event):
        key = event.keysym.lower()

        if key == "escape":
            self.quit()
            return

        if self.game_over:
            if key in ("space", "return"):
                self.reset()
            return

        key_map = {
            "up": (0, -1),
            "down": (0, 1),
            "left": (-1, 0),
            "right": (1, 0),
            "w": (0, -1),
            "s": (0, 1),
            "a": (-1, 0),
            "d": (1, 0),
        }
        if key in key_map:
            self.snake.set_direction(key_map[key])

    def update(self):
        if self.game_over:
            return

        self.snake.move()

        if self.snake.hits_self():
            self.game_over = True
            return

        if self.snake.body[0] == self.food.position:
            self.snake.grow()
            self.score += 1
            self.update_score_label()
            self.food.respawn(self.snake.body)

    def update_score_label(self):
        self.score_label.config(text=f"Score: {self.score}")

    def draw_grid(self):
        for x in range(GRID_WIDTH + 1):
            line_x = x * GRID_SIZE
            self.canvas.create_line(line_x, 0, line_x, WINDOW_HEIGHT, fill=COLOR_GRID)
        for y in range(GRID_HEIGHT + 1):
            line_y = y * GRID_SIZE
            self.canvas.create_line(0, line_y, WINDOW_WIDTH, line_y, fill=COLOR_GRID)

    def draw_game_over(self):
        self.canvas.create_rectangle(
            0,
            0,
            WINDOW_WIDTH,
            WINDOW_HEIGHT,
            fill="#000000",
            stipple="gray50",
        )
        center_x = WINDOW_WIDTH // 2
        center_y = WINDOW_HEIGHT // 2
        self.canvas.create_text(
            center_x,
            center_y - 40,
            text="Game Over",
            fill=COLOR_TEXT,
            font=self.big_font,
        )
        self.canvas.create_text(
            center_x,
            center_y + 5,
            text=f"Final Score: {self.score}",
            fill=COLOR_TEXT,
            font=self.font,
        )
        self.canvas.create_text(
            center_x,
            center_y + 45,
            text="Press SPACE to restart",
            fill=COLOR_TEXT,
            font=self.font,
        )

    def draw(self):
        self.canvas.delete("all")
        self.draw_grid()
        self.food.draw(self.canvas, COLOR_FOOD, COLOR_FOOD_INNER)
        self.snake.draw(self.canvas, COLOR_SNAKE_HEAD, COLOR_SNAKE_BODY)
        if self.game_over:
            self.draw_game_over()

    def tick(self):
        if not self.running:
            return
        self.update()
        self.draw()
        self.root.after(TICK_MS, self.tick)

    def run(self):
        self.root.mainloop()
