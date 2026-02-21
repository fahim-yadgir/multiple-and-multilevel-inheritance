class Employee:
    def __init__(self):
        self.salary = 2534
        self._increment = 500   # private variable

    @property
    def increment(self):
        return self._increment

    @increment.setter
    def increment(self, salary):
        self._increment = ((salary / self.salary) - 1) * 100

    @property
    def salaryafterincrement(self):
        return self.salary + self.salary * (self._increment / 100)


e = Employee()

e.increment = 5000   # new salary after increment
print(e.salaryafterincrement)