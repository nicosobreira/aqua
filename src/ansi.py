import sys


def flush():
    sys.stdout.flush()


def write(message: str):
    sys.stdout.write(message)


def clear():
    sys.stdout.write("\x1b[2J")


def cursor_home():
    sys.stdout.write("\x1b[H")


def cursor_move(column: int, line: int):
    sys.stdout.write(f"\x1b[{line};{column}H")


def cursor_set():
    sys.stdout.write("\x1b[?25h")


def cursor_unset():
    sys.stdout.write("\x1b[?25l")


def set_alternative_buffer():
    sys.stdout.write("\x1b[?1049h")


def unset_alternative_buffer():
    sys.stdout.write("\x1b[?1049l")
