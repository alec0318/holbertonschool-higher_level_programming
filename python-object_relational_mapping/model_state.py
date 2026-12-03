#!/usr/bin/python3
"""python file that contains the class definition of a state"""
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base


"""Defines base"""
Base = declarative_base()


"""class state that inherits the base"""


class State(Base):
    """name of table"""
    __tablename__ = "states"

    """id column"""
    id = Column(Integer, primary_key=True, nullable=False)

    """name column"""
    name = Column(String(128), nullable=False)
