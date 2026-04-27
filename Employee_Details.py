class Person:
    def __init__(self, name, id_number):
        self.name = name
        self.id_number = id_number
    
    def display(self):
        print(self.name)
        print(self.id_number)

class Employee(Person):
    def __init__(self, name, id_number, salary, post):
        self.salary = salary
        self.post = post
        super().__init__(name, id_number)
        
a = Employee("Samanyu", 2402323, 5000000, "General Manager")
a.display()