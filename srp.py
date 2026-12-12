
# SRP - Single Responsibility Principle

class Student:
    def __init__(self, name, plan):
        self.name = name
        self.plan = plan


class Course:
    def __init__(self, title, fee, seats):
        self.title = title
        self.fee = fee
        self.seats = seats


class Reservation:
    def __init__(self, student, course, price):
        self.student = student
        self.course = course
        self.price = price


class PriceService:
    def calculate(self, student, course):
        if student.plan == "Premium":
            return course.fee * 0.90

        return course.fee


class ReservationService:
    def __init__(self):
        self.reservations = []
        self.price_service = PriceService()

    def reserve(self, student, course):
        if course.seats <= 0:
            return f"{student.name}: FULL"

        price = self.price_service.calculate(student, course)

        reservation = Reservation(student, course, price)
        self.reservations.append(reservation)

        course.seats -= 1

        return f"{student.name}: Rezervuar - {price:.2f} EUR"


# Ekzekutimi i programit

course = Course("Java Advanced", 100, 1)

student1 = Student("Student1", "Premium")
student2 = Student("Student2", "Standard")

service = ReservationService()

print(service.reserve(student1, course))
print(service.reserve(student2, course))
