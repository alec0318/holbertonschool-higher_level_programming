#!/usr/bin/python3
"""Script that list all states from the states class"""
import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from model_state import Base, State


"""main function"""


def main():

    """engine is created"""
    engine = create_engine(
        "mysql+mysqldb://{}:{}@localhost/{}".format(
            sys.argv[1], sys.argv[2], sys.argv[3]
        ),
        pool_pre_ping=True
    )

    """session is started"""
    Session = sessionmaker(bind=engine)
    session = Session()

    """select states and print them"""
    try:
        states = session.query(State).order_by(State.id).all()
        for state in states:
            print("{}: {}".format(state.id, state.name))
    finally:
        session.close()


if __name__ == "__main__":
    main()
