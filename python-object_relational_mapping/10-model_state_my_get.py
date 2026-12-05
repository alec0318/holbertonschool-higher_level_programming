#!/usr/bin/python3
"""script that prints the state object with the name pass as the argument"""
import sys
from model_state import Base, State
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


"""main function"""


def main():
    """engine is created"""
    engine = create_engine(
        "mysql+mysqldb://{}:{}@localhost/{}".format(
            sys.argv[1], sys.argv[2], sys.argv[3]
        ),
        pool_pre_ping=True
    )

    """session is created"""
    Session = sessionmaker(bind=engine)
    session = Session()

    """state object with the name passed as argument is printed"""
    try:
        state = session.query(State).filter(State.name == sys.argv[4]).first()
        if state is None:
            print("Not found")
        else:
            print(state.id)
    finally:
        session.close()


if __name__ == "__main__":
    main()
