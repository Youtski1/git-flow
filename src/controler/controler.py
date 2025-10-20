from typing import (
    Any,
    List
)

class Controler:

    def __init__(
        self,
        db: List[Any]
    ):
        self.db = db

    def add(
        self,
        new_data: Any
    ):
        self.db.append(new_data)

    def get(
        self,
        id: int
    ):
        return self.db[id]


__all__ = [Controler]