
class Student:
    def __init__(self, name):
        self.name = name

    def calculate_price(self, fee):
        return fee


class StandardStudent(Student):
    def calculate_price(self, fee):
        return fee


class PremiumStudent(Student):
    def calculate_price(self, fee):
        return fee * 0.90


def reserve(student: Student):
    price = student.calculate_price(100)
    print(f"{student.name}: {price:.2f} EUR")


student1 = StandardStudent("Student1")
student2 = PremiumStudent("Student2")

reserve(student1)
reserve(student2)
