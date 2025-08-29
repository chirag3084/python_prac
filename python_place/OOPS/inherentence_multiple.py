class A:
    varA = "welcome A"
class B:
    varB = "welcome B"
class C(A,B):
    varC = "welcome c"
c1 = C()
print(c1.varC)
print(c1.varA)
print(c1.varB)

