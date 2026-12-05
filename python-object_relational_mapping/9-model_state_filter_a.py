#!/usr/bin/python3
"""lists all state objects that contain a"""
import sys
from model_state import Base, State
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


"""main function"""


def main():

    """engine is created"""
    engine = create_engine(
        "mysql+mysqldb://{}: {}@localhost/{}".format(
            sys.argv[1], sys.argv[2], sys.argv[3]
        ),
        pool_pre_ping=True
    )

    """session is created"""
    Session = sessionmaker(bind=engine)
    session = Session()

    """states that contain 'a' are printed and session is closed"""
    try:
        states = (
            session.query(State).filter(
                State.name.like("%a%")
                ).order_by(State.id)
            )
        for state in states:
            print("{}: {}".format(state.id, state.name))
    finally:
        session.close()


if __name__ == "__main__":
    main()
