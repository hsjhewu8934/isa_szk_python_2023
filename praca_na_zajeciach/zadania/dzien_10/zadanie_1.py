class Student:
    student_count = 0

    def __init__(self):
        self._grades = []
        Student.student_count += 1

    def add_grade(self, grade):
        if self.is_valid_grade(grade):
            self._grades.append(grade)
        else:
            print(f"Ocena {grade} jest niepoprawna.")
    
    def average(self):
        if not self._grades:
            return 0
        return sum(self._grades) / len(self._grades)
    
    @classmethod
    def how_many(cls):
        return f"Liczby uczniow {cls.student_count}"
    
    @staticmethod
    def is_valid_grade(grade):
        return 1 <= grade <= 6
    


student1 = Student()
student1.add_grade(5)
student1.add_grade(3)
student1.add_grade(7)
print(student1.average())

student2 = Student()
student2.add_grade(4)

print(Student.how_many())
