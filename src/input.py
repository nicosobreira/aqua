import sys
import termios
import tty
from contextlib import contextmanager


@contextmanager
def non_blocking_mode():
    """Gerenciador de contexto moderno para garantir isolamento seguro do Raw Mode."""
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd, termios.TCSADRAIN)  # Aplica raw mode após transmitir tudo pendente

        new_settings = termios.tcgetattr(fd)
        # VMIN = 0: sys.stdin.read() retorna imediatamente mesmo se não houver bytes
        new_settings[6][termios.VMIN] = 0

        # VTIME = 0: Tempo de espera zero
        new_settings[6][termios.VTIME] = 0

        termios.tcsetattr(fd, termios.TCSADRAIN, new_settings)
        yield fd
    finally:
        # Garante a restauração do terminal mesmo em caso de erro interno
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def read_key() -> str:
    """Lê e decodifica sequências de bytes de entrada com suporte para atalhos ANSI."""
    try:
        first = sys.stdin.read(1)

        if first == "\x1b":
            second: str = sys.stdin.read(1)

            if second == "":
                return "ESCAPE"

            direction = sys.stdin.read(1)

            mapping = {"A": "UP_ARROW", "B": "DOWN_ARROW", "C": "RIGHT_ARROW", "D": "LEFT_ARROW"}
            return mapping.get(direction, "UNKNOWN_ESCAPE")

        if first in ("\r", "\n"):
            return "ENTER"

        if first == "\t":
            return "TAB"

        # Atalho para capturar interrupções tradicionais como Ctrl+C no Raw Mode
        if first == "\x03":
            return "CTRL_C"

        return first
    except Exception:
        return "UNKNOW_ESCAPE"
