#Employee Work System
#Create an abstract class Employee with a normal method display(name) and an abstract method work(). Create Developer and Teacher subclasses and implement work().

from abc import ABC, abstractmethod

class Employee(ABC):
    def display(self, name):
        print("Employee Name:", name)

    @abstractmethod
    def work(self):
        pass

class developer(Employee):
    def work(self):
        print("I am a developer and I write code.")

class teacher(Employee):
    def work(self):
        print("I am a teacher and I teach students.")

dev = developer()
dev.display("John")
dev.work()
    
teach = teacher()
teach.display("Alice")
teach.work()
    
    



    