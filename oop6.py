class B():
    b=33
    def m1(self):
        print(123456)
class A(B):
    a=22

    def m1(self):
        print("SHweta")

obj=B()
print(obj.m1())
print(obj.b)
obj1=A()
print(obj1.a)
obj.m1()        