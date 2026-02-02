import tkinter as tk
from collections import deque

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def is_valid_move(maze, visited, x, y):
    return 0 <= x < len(maze) and 0 <= y < len(maze[0]) and not maze[x][y] and not visited[x][y]

def bfs_step_by_step(maze, start, end, canvas, cell_size):    
    rows, cols = len(maze), len(maze[0])
    visited = [[False] * cols for _ in range(rows)]
    parent = [[None] * cols for _ in range(rows)]  
    # BFS Queue
    queue = deque([start])
    visited[start[0]][start[1]] = True
    steps = []   
    # Start BFS
    while queue:
        x, y = queue.popleft()
        steps.append((x, y))  
       
        if (x, y) == end:
            path = []
            while parent[x][y] is not None:
                path.append((x, y))
                x, y = parent[x][y]
            path.append(start)
            path.reverse()
            return path, steps            
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if is_valid_move(maze, visited, nx, ny):
                visited[nx][ny] = True
                parent[nx][ny] = (x, y)
                queue.append((nx, ny))   
    return None, steps  

class MazeSolverGUI:
    def __init__(self, root, maze, start, end):
        self.root = root
        self.maze = maze
        self.start = start
        self.end = end
        self.cell_size = 100
        self.canvas_width = len(maze[0]) * self.cell_size
        self.canvas_height = len(maze) * self.cell_size
        self.canvas = tk.Canvas(root, width=self.canvas_width, height=self.canvas_height, bg="pink")
        self.canvas.pack()
        self.draw_maze()
        self.solve_maze_step_by_step()
    
    def draw_maze(self):
        for i in range(len(self.maze)):
            for j in range(len(self.maze[0])):
                x1 = j * self.cell_size
                y1 = i * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                if self.maze[i][j] == 1:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="black")
                else:
                    self.canvas.create_rectangle(x1, y1, x2, y2, outline="black")      
        start_x, start_y = self.start
        end_x, end_y = self.end
        self.canvas.create_oval(start_y * self.cell_size + 10, start_x * self.cell_size + 10, 
                                (start_y + 1) * self.cell_size - 10, (start_x + 1) * self.cell_size - 10, 
                                fill="grey")
        self.canvas.create_oval(end_y * self.cell_size + 10, end_x * self.cell_size + 10, 
                                (end_y + 1) * self.cell_size - 10, (end_x + 1) * self.cell_size - 10, 
                                fill="green")
    
    def solve_maze_step_by_step(self):
        path, steps = bfs_step_by_step(self.maze, self.start, self.end, self.canvas, self.cell_size)             
        if path:
            for step in steps:
                self.highlight_path(step[0], step[1])
                self.root.update()  
                self.root.after(300)    
            for (x, y) in path:
                self.highlight_path(x, y, fill="green")
        else:
            print("No path found.")
    
    def highlight_path(self, x, y, fill="red"):   
        x1 = y * self.cell_size
        y1 = x * self.cell_size
        x2 = x1 + self.cell_size
        y2 = y1 + self.cell_size
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill, outline="green")



maze = [
    [0, 0, 0, 0, 0, 0],
    [0, 1, 1, 0, 1, 0],
    [0, 1, 0, 1, 0, 0],
    [0, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0],
    [0, 0, 0, 1, 0, 0],
    [0, 1, 0, 1, 0, 0]
]
start = (0, 0) 
end = (6,2)

root = tk.Tk()
root.title("Maze Solver")
root.geometry("1000x1000")  
maze_solver = MazeSolverGUI(root, maze, start, end)
root.mainloop()
