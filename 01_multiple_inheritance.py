class Company:
    company = "BMW"
    def comshow(self):
        print(f"The company name is {self.company}")

class Type:
    types = "4WHEELER"
    def typeshow(self):
        print(f"The type is {self.types}")

class info(Company,Type):
    name = "Saihan"
    def inofshow(self):
        print(f"Tne future owner of {self.company} type is {self.types} and the owner name is {self.name}")

c = Company()
t = Type()
i = info()

c.comshow()
t.typeshow()
i.inofshow()