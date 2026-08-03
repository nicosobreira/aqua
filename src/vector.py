from dataclasses import dataclass


@dataclass
class Vector:
    x: int
    y: int


def new(x: int, y: int) -> Vector:
    return Vector(x, y)
