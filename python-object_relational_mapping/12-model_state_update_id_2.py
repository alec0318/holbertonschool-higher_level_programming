#!/usr/bin/python3
"""script that changes the name of a State"""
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

    """state is updated"""
    try:
        state = session.query(State).filter(State.id == 2).first()
        if state is not None:
            state.name = "New Mexico"
            session.commit()
    finally:
        session.close()


if __name__ == "__main__":
    main()
