class A:
    def m1(self):
        print("método de A")

class B(A):
    def m2(self):
        print("m1->método de B")

class C(A):
    def m2(self):
        print("m1->método de C")

class D(B,C):
    pass

d=D()
print(dir(D))
d.m1()
d.m2()