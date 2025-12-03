from sqlalchemy import Column,Integer,String,Float,create_engine,ForeignKey
from sqlalchemy.orm import declarative_base,Session,relationship,Mapped, mapped_column,DeclarativeBase

Base = declarative_base()

class Student(Base):
    __tablename__ = "student"
    id    = Column(Integer,primary_key=True)
    name  = Column(String, nullable=False)
    profile = relationship("StudentProfile", back_populates="student", uselist=False)

class StudentProfile(Base):
    __tablename__ = "student_profile"
    id    = Column(Integer,primary_key=True)
    bio = Column(String)
    student_id = Column(Integer, ForeignKey("student.id"),unique=True) # to robi z tego 1:1
    user = relationship("Student", back_populates="profile")

class Teacher(Base):
    __tablename__ = "teacher"
    id    = Column(Integer,primary_key=True)
    name  = Column(String, nullable=False)

# 1:n – lista zamówień
    courses = relationship("Course", back_populates="")

class Course(Base):
    __tablename__ = "course"
    id    = Column(Integer,primary_key=True)
    name  = Column(String, nullable=False)
    teacher_id = Column(Integer, ForeignKey("teacher.id"))
    # n:1 do User
    user = relationship("teacher", back_populates="orders")    

class Ennrolments(Base):
    __tablename__ = "enrollments"
    id    = Column(Integer,primary_key=True)
    name  = Column(String, nullable=False)

engine = create_engine("sqlite:///zd1.db")    
Base.metadata.create_all(engine)

