#!/usr/bin/python3
"""script that adds the state Louisiana"""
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

    """new state is added and its id is printed"""
    try:
        new_state = State(name="Louisiana")
        session.add(new_state)
        session.commit()
        print(new_state.id)
    finally:
        session.close()


if __name__ == "__main__":
    main()
