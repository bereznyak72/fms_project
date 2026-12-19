from sqlalchemy import Column, Integer, String, Date, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from database.connection import Base


class ForeignCitizen(Base):
    __tablename__ = "foreign_citizens"
    id = Column(Integer, primary_key=True)
    name = Column(String, default="Иностранный гражданин")
    is_program_member = Column(Boolean, default=True)


class Questionnaire(Base):
    __tablename__ = "questionnaires"
    id = Column(Integer, primary_key=True)
    citizen_id = Column(Integer, ForeignKey("foreign_citizens.id"))
    status = Column(String)
    arrival_date = Column(Date)
    citizen = relationship("ForeignCitizen")


class Point(Base):
    __tablename__ = "points"
    id = Column(Integer, primary_key=True)
    content = Column(String)
    days = Column(Integer)


class RoadMap(Base):
    __tablename__ = "roadmaps"
    id = Column(Integer, primary_key=True)
    questionnaire_id = Column(Integer, ForeignKey("questionnaires.id"))
    elements = relationship("RoadMapElement", back_populates="roadmap", cascade="all, delete-orphan")


class RoadMapElement(Base):
    __tablename__ = "roadmap_elements"
    id = Column(Integer, primary_key=True)
    roadmap_id = Column(Integer, ForeignKey("roadmaps.id"))
    content = Column(String)
    deadline = Column(Date)
    roadmap = relationship("RoadMap", back_populates="elements")
