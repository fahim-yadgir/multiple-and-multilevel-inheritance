class employeee:
    a = 1

    @classmethod
    def show(cls):
        print(f"the class attribute of a is {cls.a}")

    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    
    @name.setter
    def name(self,value):
        self.fname  = value.split(" ")[0]
        self.lname  = value.split(" ")[1]


e = employeee()
e.a = 54

e.name = "fahim yadgir"
print(e.fname,e.lname)
e.show()
