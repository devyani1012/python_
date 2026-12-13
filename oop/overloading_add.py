class Addition:
    def __init__(self, a):
        self.a = a

    def __add__(self, other):
        return self.a + other.a


obj1 = Addition(10)
obj2 = Addition(20)

print("Addition:", obj1 + obj2)