class A:
    a=29
    b="Loop"

    def __init__(self,b,c):
        self.b=b
        self.c=c
    def m2(self):
        print("Akash")
        print(self.b + self.c)

obj=A(5,7)
print(obj.a)
print(obj.b)
obj.m2()

