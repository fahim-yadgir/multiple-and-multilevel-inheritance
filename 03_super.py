class railinfo:
    TrainNo = 85520
    Types = "Super fast"
    def __init__(self):
        print("Hello railways")
        

    def railshow(self):
        print(f"The train no {self.TrainNo} and the type of this train is {self.Types}")
        return 0
class ways(railinfo):
     ways = "Pune to solapur"
     def __init__(self):
        super().__init__()
        print("Hello ways")
     def waysz(self):
        print(f"the train no {self.TrainNo} is going {self.ways} ") 
        return 0
class status(ways):
    name = "Fahim"
    def __init__(self):
        super().__init__()
        print("Hello status")
    def statuss(self):
        print(f"The passenger name {self.name} is booked train {self.ways} and passenger name is {self.name}")
        return 0

r = railinfo()
print(r.railshow())
w = ways()
print(w.waysz) 

s = status()
print(s.statuss())
# r.railshow()
# w.waysz()
# s.statuss()