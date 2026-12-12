
from abc import ABC, abstractmethod


class ReservationInterface(ABC):
    @abstractmethod
    def reserve(self):
        pass


class CancellationInterface(ABC):
    @abstractmethod
    def cancel(self):
        pass


class Student(ReservationInterface):
    def reserve(self):
        print("Studenti rezervoi kursin.")


class Administrator(ReservationInterface,
                    CancellationInterface):

    def reserve(self):
        print("Administratori rezervoi kursin.")

    def cancel(self):
        print("Administratori anuloi rezervimin.")


student = Student()
admin = Administrator()

student.reserve()
admin.reserve()
admin.cancel()
