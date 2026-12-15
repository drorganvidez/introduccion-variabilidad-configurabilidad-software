from dataclasses import dataclass


@dataclass
class Tarea:
    id: int
    titulo: str
    hecha: bool = False
