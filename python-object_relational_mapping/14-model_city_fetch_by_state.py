#!/usr/bin/python3
"""Script that prints all city objects from the database"""
import sys
from model_state import Base, State
from model_city import City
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

    """city objects are printed"""
    try:
        rows = session.query(State.name, City.id, City.name).filter(
            State.id == City.state_id).order_by(City.id).all()

        for state_name, city_id, city_name in rows:
            print("{}: ({}) {}".format(state_name, city_id, city_name))
    finally:
        session.close()


if __name__ == "__main__":
    main()
