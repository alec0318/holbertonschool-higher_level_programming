#!/usr/bin/python3
"""python file that creates the city table"""
from sqlalchemy import Column, Integer, String, ForeignKey
from model_state import Base


"""City class that inherits from Base"""


class City(Base):

    """table is crated"""
    __tablename__ = "cities"

    """id is added"""
    id = Column(Integer, primary_key=True, nullable=False)

    """name is added"""
    name = Column(String(128), nullable=False)

    """state id is added"""
    state_id = Column(Integer, ForeignKey("states.id"), nullable=False)
