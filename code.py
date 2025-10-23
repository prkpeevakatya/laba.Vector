class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, new):
        new_x = self.x + new.x
        new_y = self.y + new.y
        new_z = self.z + new.z
        return Vector(new_x, new_y, new_z)

    def __sub__(self, new):
        new_x = self.x - new.x
        new_y = self.y - new.y
        new_z = self.z - new.z
        return Vector(new_x, new_y, new_z)

    def __mul__(self, new):
        if type(new) == Vector:
            return self.x * new.x + self.y * new.y + self.z * new.z
        elif type(new) == int:
            return Vector(self.x * new, self.y * new, self.z * new)

    def __neg__(self):
        return Vector(self.x * (-1), self.y * (-1), self.z * (-1))

    def __xor__(self, new):
        return Vector((self.y * new.z - self.z * new.y),           #x компонента
                      ((-1) * (self.x * new.z - self.z * new.x)),  #y компонента
                      (self.x * new.y - self.y * new.x))           #z компонента

    def __getitem__(self, key):
        if key == 0:
            return self.x
        elif key == 1:
            return self.y
        elif key == 2:
            return self.z
        else:
            print('ERROR_OF_KEY')

    def __setitem__(self, key, value):
        if key == 0:
            self.x = value
        elif key == 1:
            self.y = value
        elif key == 2:
            self.z = value
        else:
            print('ERROR_OF_KEY')


    def __abs__(self):
        return (sqrt(self.x ** 2 + self.y ** 2 + self.z ** 2))

    def __str__(self):
        return f'({self.x}, {self.y}, {self.z})'


a = Vector(1, -2, 3)
b = Vector(-4, 5, -6)

print('a - ', a)
print('b - ', b)

c = a + b
d = b - a

print('c - ', c)
print('d - ', d)

e = a * 5
f = a * b

print('e - ', e)
print('f - ', f)

q = -a
e[0] = 12

print('q - ', q)
print('e - ', e)

l = a ^ b

print('l - ', l)

