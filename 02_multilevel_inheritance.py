class Employee:
    company = "ITC"
    def EmpShow(self):
        print(f"the company name is {self.company}")

class Coder(Employee):
    language = "Python"
    def LangShow(self):
        print(f"The emplyee known languag is {self.language} and company is {self.company}")

class Info(Coder):
    name = "Fahim"
    def inofshow(self):
        print(f"The employee name is {self.name} and company is {self.company} and language know is {self.language} ")

E = Employee()
C = Coder()
I = Info()

E.EmpShow()
C.LangShow()
I.inofshow()