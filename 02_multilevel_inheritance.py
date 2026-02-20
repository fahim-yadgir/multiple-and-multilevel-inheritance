class railinfo:
    TrainNo = 85520
    Types = "Super fast"
    def railshow(self):
        print(f"The train no {self.TrainNo} and the type of this train is {self.Types}")

class ways(railinfo):
     ways = "Pune to solapur"
     def waysz(self):
        print(f"the train no {self.TrainNo} is going {self.ways} ") 

class status(ways):
    name = "Fahim"
    def statuss(self):
        print(f"The passenger name {self.name} is booked train {self.ways} and passenger name is {self.name}")


r = railinfo()
w = ways()
s = status()

r.railshow()
w.waysz()
s.statuss()