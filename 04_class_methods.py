class employeee:
    a =1
    @classmethod
    def show(cls):
        print(f"the class attribute of a is {cls.a}")

e = employeee()
e.a = 54
e.show()
