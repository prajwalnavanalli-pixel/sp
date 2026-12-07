

from p1 import MYCLASS

obj1 = MYCLASS(50)

# Accessing the public attribute
# in another module in the same package
print(MYCLASS.a)

obj1.meth()

print(obj1.p)


from p1 import MYCLASS

obj1 = MYCLASS(p)

# Accessing protected attributes in
# another model in same in sub package
print(MYCLASS._a)

obj1.meth()

print(obj1._p)



