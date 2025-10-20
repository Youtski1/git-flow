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

    def delete(
        self,
        id: int
    ):
        self.db.pop(id)


__all__ = [Controler]