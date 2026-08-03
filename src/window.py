import shutil
import sys
from dataclasses import dataclass

import ansi
from vector import Vector


@dataclass
class Window:
    start: Vector
    end: Vector


def is_inside_terminal_check(x: int, y: int):
    """Verifica se a coordenada está dentro do terminal. Se não estiver o programa é parado."""
    width, height = shutil.get_terminal_size()

    if x < 0 or y < 0 or x > width or y > height:
        sys.exit("Os pontos estão fora do terminal")


def is_inside_window(window: Window, x: int, y: int) -> bool:
    return x >= 0 and y >= 0 and x <= window.end.x and y <= window.end.y


def new(x: int, y: int, width: int, height: int) -> Window:
    end_x = x + width
    end_y = y + height

    is_inside_terminal_check(x, y)
    is_inside_terminal_check(end_x, end_y)

    return Window(start=Vector(x, y), end=Vector(end_x, end_y))


# NOTE: Será que deve ficar aqui


def move_cursor(window: Window, x: int, y: int):
    new_x: int = x + window.start.x
    new_y: int = y + window.start.y

    if is_inside_window(window, new_x, new_y):
        ansi.cursor_move(new_x, new_y)


def write_string(window: Window, x: int, y: int, string: str):
    end_x = x + len(string)

    if is_inside_window(window, end_x, y):
        move_cursor(window, x, y)
        ansi.write(string)
