#!/usr/bin/python3
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
"""python file that contains the class definition of a state"""


"""Defiines base"""
Base = declarative_base()


"""class state that inherits the base"""


class State(Base):
    """name of table"""
    __tablename__ = "states"

    """id column"""
    id = Column(Integer, primary_key=True, nullable=False)

    """name column"""
    name = Column(String(128), nullable=False)
