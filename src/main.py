from .controler import Controler
from .database import db


def main():
    controler = Controler(db=db)

if __name__ == "__main__":
    main()