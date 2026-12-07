

class MYCLASS:
    a = 10

    def __init__(self, p):
        self.p = p

    def meth(self):
        # Accessing the public attribute inside the class
        print(MYCLASS.a)
        print(self.p)


obj = MYCLASS(20)
obj.meth()

# Accessing the public attribute outside the class
print(MYCLASS.a)
print(obj.p)


# 2.protected attribute
class MYCLASS:
    _a = 10          # Protected variable

    def __init__(self, p):
        self._p = p  # Protected instance variable

    def meth(self):
        # accessing the protected attribute 
        # inside the class
        print(MYCLASS._a)
        print(self._p)


obj = MYCLASS(20)

# Accessing inside class
obj.meth()

# Accessing outside class
print(MYCLASS._a)
print(obj._p)


# private specifiers
class MYCLASS:
    __a = 10

    def __init__(self, p):
        self.__p = p

    def meth(self):
        print(MYCLASS.__a)
        print(self.__p)


obj = MYCLASS(20)

obj.meth()

print(MYCLASS._MYCLASS__a)
print(obj._MYCLASS__p)

