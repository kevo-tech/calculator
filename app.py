"""Simple Snake game using Tkinter.

Run: python app.py

This implementation uses only the Python standard library (tkinter, random).
Controls: arrow keys to move, Space to restart after game over.
"""

import random
import tkinter as tk
from typing import List, Tuple

CELL_SIZE = 20
WIDTH = 30  # number of cells horizontally
HEIGHT = 20  # number of cells vertically
DELAY = 100  # ms between moves (lower is faster)


class SnakeGame(tk.Frame):
	def __init__(self, master: tk.Tk):
		super().__init__(master)
		self.master = master
		self.master.title("Snake - Tkinter")
		self.canvas = tk.Canvas(self, width=WIDTH * CELL_SIZE, height=HEIGHT * CELL_SIZE, bg="black")
		self.canvas.pack()
		self.pack()

		self.direction = "Right"
		self.running = False
		self.score = 0

		self._init_game_state()
		self._bind_keys()
		self._draw()
		self.after(DELAY, self._game_loop)

	def _init_game_state(self):
		mid_x = WIDTH // 2
		mid_y = HEIGHT // 2
		self.snake: List[Tuple[int, int]] = [(mid_x - i, mid_y) for i in range(5)]
		self._place_food()
		self.direction = "Right"
		self.running = True
		self.score = 0

	def _bind_keys(self):
		self.master.bind('<Left>', lambda e: self._change_direction('Left'))
		self.master.bind('<Right>', lambda e: self._change_direction('Right'))
		self.master.bind('<Up>', lambda e: self._change_direction('Up'))
		self.master.bind('<Down>', lambda e: self._change_direction('Down'))
		self.master.bind('<space>', lambda e: self._restart())

	def _change_direction(self, new_dir: str):
		# Prevent reversing direction directly
		opposites = {'Left': 'Right', 'Right': 'Left', 'Up': 'Down', 'Down': 'Up'}
		if opposites.get(new_dir) == self.direction:
			return
		self.direction = new_dir

	def _place_food(self):
		available = {(x, y) for x in range(WIDTH) for y in range(HEIGHT)} - set(self.snake)
		self.food = random.choice(list(available))

	def _game_loop(self):
		if self.running:
			self._move_snake()
			self._check_collisions()
			self._draw()
		self.after(DELAY, self._game_loop)

	def _move_snake(self):
		head_x, head_y = self.snake[0]
		if self.direction == 'Left':
			head_x -= 1
		elif self.direction == 'Right':
			head_x += 1
		elif self.direction == 'Up':
			head_y -= 1
		elif self.direction == 'Down':
			head_y += 1

		new_head = (head_x, head_y)
		self.snake.insert(0, new_head)

		if new_head == self.food:
			self.score += 1
			self._place_food()
		else:
			self.snake.pop()

	def _check_collisions(self):
		head = self.snake[0]
		x, y = head
		# Wall collisions
		if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
			self._game_over()
			return
		# Self collisions
		if head in self.snake[1:]:
			self._game_over()

	def _draw(self):
		self.canvas.delete('all')
		# Draw food
		fx, fy = self.food
		self._draw_cell(fx, fy, 'red')
		# Draw snake
		for i, (x, y) in enumerate(self.snake):
			color = '#00FF00' if i == 0 else '#008000'
			self._draw_cell(x, y, color)
		# Draw score
		self.canvas.create_text(5, 5, anchor='nw', fill='white', font=('TkDefaultFont', 12), text=f'Score: {self.score}')

	def _draw_cell(self, cell_x: int, cell_y: int, color: str):
		x1 = cell_x * CELL_SIZE
		y1 = cell_y * CELL_SIZE
		x2 = x1 + CELL_SIZE
		y2 = y1 + CELL_SIZE
		self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='')

	def _game_over(self):
		self.running = False
		w = WIDTH * CELL_SIZE
		h = HEIGHT * CELL_SIZE
		self.canvas.create_rectangle(0, 0, w, h, fill='black', stipple='gray50')
		self.canvas.create_text(w // 2, h // 2 - 20, fill='white', font=('TkDefaultFont', 20), text='Game Over')
		self.canvas.create_text(w // 2, h // 2 + 10, fill='white', font=('TkDefaultFont', 14), text=f'Final Score: {self.score}')
		self.canvas.create_text(w // 2, h // 2 + 40, fill='white', font=('TkDefaultFont', 12), text='Press Space to restart')

	def _restart(self):
		if not self.running:
			self._init_game_state()
			self._draw()


def main():
	root = tk.Tk()
	game = SnakeGame(root)
	root.mainloop()


if __name__ == '__main__':
	main()
