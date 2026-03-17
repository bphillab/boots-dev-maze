from tkinter import Tk, BOTH, Canvas
from time import sleep
import random

class Window:
    def __init__(self, width, height):
        self.__root = Tk()
        self.__root.title("Maze Solver")
        self.__root.protocol("WM_DELETE_WINDOW", self.close)
        self.__canvas = Canvas(self.__root, bg="white", height=height, width=width)
        self.__canvas.pack(fill=BOTH, expand=1)
        self.__running = False

    def redraw(self):
        self.__root.update_idletasks()
        self.__root.update()

    def wait_for_close(self):
        self.__running = True
        while self.__running:
            self.redraw()
        print("window closed...")

    def draw_line(self, line, fill_color="black"):
        line.draw(self.__canvas, fill_color)

    def close(self):
        self.__running = False


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Line:
    def __init__(
        self,
        p1,
        p2,
    ):
        self.p1 = p1
        self.p2 = p2

    def draw(self, canvas, fill_color="black"):
        canvas.create_line(
            self.p1.x, self.p1.y, self.p2.x, self.p2.y, fill=fill_color, width=2
        )

class Cell:
    def __init__(self, win:Window=None):
        self.__win = win
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__y1 = -1
        self.__x2 = -1
        self.__y2 = -1
        self.visited = False

    def draw(self,x1,y1,x2,y2):
        if self.__win is None:
            return
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2
        if self.has_left_wall:
            self.__win.draw_line(Line(Point(x1,y1),Point(x1,y2)))
        else:
            print("draw left white line")
            self.__win.draw_line(Line(Point(x1,y1),Point(x1,y2)),fill_color="white")
        if self.has_right_wall:
            self.__win.draw_line(Line(Point(x2,y1),Point(x2,y2)))
        else:
            print("draw right white line")
            self.__win.draw_line(Line(Point(x2,y1),Point(x2,y2)),fill_color="white")
        if self.has_top_wall:
            self.__win.draw_line(Line(Point(x1,y1),Point(x2,y1)))
        else:
            print("draw top white line")
            self.__win.draw_line(Line(Point(x1,y1),Point(x2,y1)),fill_color="white")
        if self.has_bottom_wall:
            self.__win.draw_line(Line(Point(x1,y2),Point(x2,y2)))
        else:
            print("draw bottom white line")
            self.__win.draw_line(Line(Point(x1,y2),Point(x2,y2)),fill_color="white")

    def draw_move(self, to_cell,undo = False):
        if not undo:
            line_color ="red"
        else:
            line_color = "gray"
        cx1, cy1 = self.get_center()
        cx2, cy2 = to_cell.get_center()
        self.__win.draw_line(Line(Point(cx1,cy1),Point(cx2,cy2)),line_color)

    def get_center(self):
        return (self.__x1 + self.__x2) / 2, (self.__y1 + self.__y2) / 2

class Maze:
    def __init__(
            self,
            x1,
            y1,
            num_rows,
            num_cols,
            cell_size_x,
            cell_size_y,
            win=None,
            seed=None
    ):
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells = []
        self.__create_cells()
        if seed is not None:
            random.seed(seed)
    def __create_cells(self):
        for i in range(self.__num_cols):
            temp_cells = []
            for j in range(self.__num_rows):
                temp_cells.append(Cell(self.__win))
            self.__cells.append(temp_cells)
        for i in range(self.__num_rows):
            for j in range(self.__num_cols):
                print(f"make cell {i} {j}")
                self.__draw_cells(j,i)
        self.__break_entrance_and_exit()
        self.__break_walls_r(0,0)
        self.__reset_cells_visited()
    def __draw_cells(self,i,j):
        print(f"draw cell {i} {j}")
        if self.__win is None:
            return
        x1 = self.__x1 + j * self.__cell_size_x
        y1 = self.__y1 + i * self.__cell_size_y
        x2 = x1 + self.__cell_size_x
        y2 = y1 + self.__cell_size_y
        self.__cells[i][j].draw(x1,y1,x2,y2)
        self.__animate()
    def __animate(self):
        self.__win.redraw()
        sleep(0.05)
    def __break_entrance_and_exit(self):
        print("break entrance and exit")
        self.__cells[0][0].has_top_wall = False
        self.__cells[self.__num_cols - 1][self.__num_rows - 1].has_bottom_wall = False
        print("Break entrance and exit done")
        self.__draw_cells(0,0)
        self.__draw_cells(self.__num_cols - 1,self.__num_rows - 1)
    def __break_walls_r(self,i,j):
        self.__cells[i][j].visited  = True
        to_visit = []
        if i > 0 and self.__cells[i-1][j].visited == False:
            to_visit.append((i-1,j,"top"))
        if i < self.__num_cols - 1 and self.__cells[i+1][j].visited == False:
            to_visit.append((i+1,j,"bottom"))
        if j > 0 and self.__cells[i][j-1].visited == False:
            to_visit.append((i,j-1,"left"))
        if j < self.__num_rows - 1 and self.__cells[i][j+1].visited == False:
            to_visit.append((i,j+1,"right"))
        if len(to_visit) == 0:
            print("dead end")
            self.__draw_cells(i, j)
            return
        else:
            vist = random.choice(to_visit)
            if vist[2] == "left":
                self.__cells[vist[0]][vist[1]].has_right_wall = False
                self.__cells[i][j].has_left_wall = False
            if vist[2] == "right":
                self.__cells[vist[0]][vist[1]].has_left_wall = False
                self.__cells[i][j].has_right_wall = False
            if vist[2] == "bottom":
                self.__cells[vist[0]][vist[1]].has_top_wall = False
                self.__cells[i][j].has_bottom_wall = False
            if vist[2] == "top":
                self.__cells[vist[0]][vist[1]].has_bottom_wall = False
                self.__cells[i][j].has_top_wall = False
            print(f"break wall {vist[0]} {vist[1]}")
            self.__draw_cells(i,j)
            self.__break_walls_r(vist[0],vist[1])

    def __reset_cells_visited(self):
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__cells[i][j].visited = False

    def solve(self):
        self._solve_r(0,0)
    def _solve_r(self,i,j):
        print(f"solve {i} {j}")
        print(f"left wall {self.__cells[i][j].has_left_wall}")
        print(f"right wall {self.__cells[i][j].has_right_wall}")
        print(f"top wall {self.__cells[i][j].has_top_wall}")
        print(f"bottom wall {self.__cells[i][j].has_bottom_wall}")
        self.__animate()
        self.__cells[i][j].visited = True
        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True
        if i > 0 and self.__cells[i-1][j].visited == False and not self.__cells[i][j].has_top_wall:
            self.__cells[i][j].draw_move(self.__cells[i-1][j],True)
            if self._solve_r(i-1,j):
                return True
        if i < self.__num_cols - 1 and self.__cells[i+1][j].visited == False and not self.__cells[i][j].has_bottom_wall:
            self.__cells[i][j].draw_move(self.__cells[i+1][j],True)
            if self._solve_r(i+1,j):
                return True
        if j > 0 and self.__cells[i][j-1].visited == False and not self.__cells[i][j].has_left_wall:
            self.__cells[i][j].draw_move(self.__cells[i][j-1],True)
            if self._solve_r(i,j-1):
                return True
        if j < self.__num_rows - 1 and self.__cells[i][j+1].visited == False and not self.__cells[i][j].has_right_wall:
            self.__cells[i][j].draw_move(self.__cells[i][j+1],True)
            if self._solve_r(i,j+1):
                return True
        return False
