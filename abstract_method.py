from abc import ABC, abstractmethod

class Absclass(ABC):

    def print(self,x):
        print("Passed Value:",x)

    @abstractmethod
    def rask(self):
        print("We are inside an abstract task")

    
class test_class(Absclass):
    def task(self):
        print("We are inside a task method")

test_obj = test_class()
test_obj.task()
test_obj.print(100)
