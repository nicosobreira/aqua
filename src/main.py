import time
from dataclasses import dataclass

import ansi
import input
import window


@dataclass
class App:
    is_running: bool
    x: int
    window: window.Window


def new() -> App:
    return App(is_running=True, x=0, window=window.new(5, 5, 40, 20))


def process_input(app: App):
    key: str = input.read_key()

    match key:
        case "CTRL_C":
            app.is_running = False
        case "ESCAPE":
            app.is_running = False
        case _:
            pass


def update(app: App):
    app.x += 1


def draw(app: App):
    ansi.clear()
    ansi.cursor_home()

    window.write_string(app.window, app.x, 10, "x")

    ansi.flush()


def loop(app: App):
    FPS: int = 30
    NANO_PER_SECONDS: int = int(1e9 / FPS)

    lag: int = 0

    previous: int = time.time_ns()
    while app.is_running:
        current: int = time.time_ns()
        elapsed: int = current - previous

        previous = current
        lag += elapsed

        process_input(app)

        while lag >= NANO_PER_SECONDS:
            update(app)
            draw(app)

            lag -= NANO_PER_SECONDS


def terminal_setup():
    ansi.set_alternative_buffer()
    ansi.cursor_unset()
    ansi.flush()


def terminal_cleanup():
    ansi.clear()
    ansi.unset_alternative_buffer()
    ansi.cursor_set()
    ansi.flush()


def main():
    app: App = new()

    terminal_setup()
    with input.non_blocking_mode():
        loop(app)

    terminal_cleanup()


# AI: Por que usar esse if e declarar a função main?
# - Manter o escopo global limpo;
# - Possibilita testes unitários.
if __name__ == "__main__":
    main()
