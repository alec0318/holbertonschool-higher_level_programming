#!/usr/bin/python3
"""Script that prints the first state object from the db"""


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

    """print the first state"""
    try:
        state = session.query(State).order_by(State.id).first()
        if state is None:
            print("Nothing")
        else:
            print("{}: {}".format(state.id, state.name))
    finally:
        session.close()


if __name__ == "__main__":
    main()
