class Person:
    def __init__(self, Fname, Lname):
        self.Fname = Fname
        self.Lname = Lname

    def printname(self):
        print(self.Fname, self.Lname)
    
class student(Person):
    def __init__(self, Fname, Lname, Year):
        self.Year = Year
        super().__init__(Fname, Lname)

STD = student("Samanyu", "Siram", 2026)
STD.printname()
print(STD.Year)