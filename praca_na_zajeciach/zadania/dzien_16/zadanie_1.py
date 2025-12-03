from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Table,
    create_engine,
)
from sqlalchemy.orm import (
    declarative_base,
    relationship,
    Session,
)

Base = declarative_base()


enrollments = Table(
    "enrollments",
    Base.metadata,
    Column("student_id", ForeignKey("students.id"), primary_key=True),
    Column("course_id", ForeignKey("courses.id"), primary_key=True),
)

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    profile = relationship(
        "StudentProfile",
        back_populates="student",
        uselist=False,
        cascade="all, delete-orphan",
    )

    courses = relationship(
        "Course",
        secondary=enrollments,
        back_populates="students",
    )



class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)
    bio = Column(String)
    city = Column(String)

    student = relationship("Student", back_populates="profile")


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    courses = relationship("Course", back_populates="teacher")


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    teacher_id = Column(Integer, ForeignKey("teachers.id"))

    teacher = relationship("Teacher", back_populates="courses")

    students = relationship(
        "Student",
        secondary=enrollments,
        back_populates="courses",
    )


engine = create_engine("sqlite:///courses.db", echo=False)
Base.metadata.create_all(engine)

with Session(engine) as session:
    t1 = Teacher(name="Jan Kowalski")
    t2 = Teacher(name="Anna Nowak")

    c1 = Course(title="Python od podstaw", teacher=t1)
    c2 = Course(title="Zaawansowany SQL", teacher=t1)
    c3 = Course(title="Wprowadzenie do Data Science", teacher=t2)

    s1 = Student(name="Kamil Student")
    s1.profile = StudentProfile(bio="Lubi backend", city="Gdańsk")

    s2 = Student(name="Ola Kursantka")
    s2.profile = StudentProfile(bio="Interesuje się danymi", city="Warszawa")

    s1.courses.append(c1)
    s1.courses.append(c2)

    s2.courses.append(c1)
    s2.courses.append(c3)

    session.add_all([t1, t2, c1, c2, c3, s1, s2])
    session.commit()


with Session(engine) as session:
    teacher_name = "Jan Kowalski"
    teacher = session.query(Teacher).filter_by(name=teacher_name).one()

    for course in teacher.courses:
        print(f"- {course.title}")

    students = session.query(Student).all()
    for student in students:
        course_titles = ", ".join(c.title for c in student.courses)
        print(f"{student.name}: {course_titles}")

    student_name = "Kamil Student"
    student = session.query(Student).filter_by(name=student_name).one()
    print(f"Student: {student.name}")
    print(f"Bio: {student.profile.bio}")
    print(f"Miasto: {student.profile.city}")

    course_title = "Python od podstaw"
    course = session.query(Course).filter_by(title=course_title).one()

    print(f"Kurs: {course.title}")
    for st in course.students:
        print(f"- {st.name}")
