class company:
    company="ITC"
    def comshow(self):
        print(f"The company name is {self.company}")

class language:
    languages="Python"
    def lanshow(self):
        print(f"The employee langauge used are {self.languages}")

class info(company,language):
    name = "fahim"
    def showinfo(self):
        print(f"The company name {self.company} is used language is {self.languages} and {self.name} is working in this company")


c = company()
l = language()
i = info()


i.comshow()
i.lanshow()
i.showinfo()