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


__all__ = [Controler]