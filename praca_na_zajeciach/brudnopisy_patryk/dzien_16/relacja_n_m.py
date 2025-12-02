from sqlalchemy import Column, Integer, String, Float, create_engine, ForeignKey
from sqlalchemy.orm import declarative_base, Session, relationship
from sqlalchemy import Table


Base = declarative_base()


student_course = Table(
    "studen_course",
    Base.metadata,
    Column("student_id", ForeignKey("students.id"), primary_key=True),
    Column("course_id", ForeignKey("courses.id"), primary_key=True),
)


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    courses = relationship(
        "Course", 
        secondary=student_course,
        back_populates="students"
    )


class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses",
    )


engine = create_engine("sqlite:///relation_m_n.db")

Base.metadata.create_all(engine)


with Session(engine) as session:
    student = Student(name="Anna")
    course = Course(title="Python od podstaw")

    student.courses.append(course)

    session.add(student)

    session.commit()

