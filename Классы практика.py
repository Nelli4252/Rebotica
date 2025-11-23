class Cow:
    def __init__(self,color="white",spots="black"):
        self.color = color
        self.spots = spots

    def My(self):
        print(f"Myyy {self.color}")

cow1 = Cow(color="white",spots="grey")
print(cow1.__dict__)
cow2 = Cow(color="brown",spots="white")
print(cow2.__dict__)
cow3 = Cow(spots="brown")
print(cow3.__dict__)
cow4 = Cow()
print(cow4.__dict__)

cow2.My()
cow4.My()