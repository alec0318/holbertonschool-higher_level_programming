#!/usr/bin/python3
"""script that deletes all states that contain the letter a"""
import sys
from model_state import Base, State
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def main():
    engine = create_engine(
        "mysql+mysqlb+://{}:{}@localhost/{}".format(
            sys.argv[1], sys.argv[2], sys.argv[3]
        ),
        pool_pre_ping=True
    )

    Session = sessionmaker(bind=engine)
    session = Session()

    try:
        states = session.query(State).filter(
            State.name.like("%a%").all()
            )
        for state in states:
            session.delete(state)
            session.commit()
    finally:
        session.close()


if __name__ == "__main__":
    main()
