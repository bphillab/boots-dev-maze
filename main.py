from graphics import (Window,
                      Line,
                      Point,
                      Cell,
                      Maze)


def main():
    win = Window(800, 600)
    maze = Maze(0,0,10,12,10,10,win,42)
    #maze = Maze(0,0,5,5,10,10,win)
    maze.solve()
    win.wait_for_close()


main()
