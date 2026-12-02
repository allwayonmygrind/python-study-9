class Person:
    def __init__(self, name, age, height, sleep,
                weight=None,job=None,blood=None,
                gender=None,health=None):
        self.name = name
        self.age = age
        self.height = height
        self.sleep = sleep
        self.weight = weight
        self.job = job
        self.blood = blood
        self.gender = gender
        self.health = health

    def show(self):
        print(self.name,
            self.age,
            self.height,
            self.gender,
            self.weight,
            self.job,
            self.blood,
            self.sleep,
            self.health)

p1 =Person('김수빈',21,173,False)
p2 = Person('김수진',21,167,False)

p1.weight = 77
p1.job = 'student'
p1.blood = 'A'
p1.gender = 'male'
p1.health = 'notHealthy'
p1.show()

print('-------')# --------

class Monitor:
    def __init__(self, inch, company, model):
        self.inch = inch
        self.company = company
        self.model = model

    def print_info(self):
        print(f'제조사 : {self.company}, 모델명 : {self.model}, 인치 : {self.inch}')

p1 = Monitor(*input('제조사 모델명 인치를 입력해주세요 : ').split(' '))
p1.print_info()

print('-------')#------

class TV:
    def __init__(self,icon,years,inch):
        self.icon = icon
        self.years = years
        self.inch = inch

    def show(self):
        print(f'{self.icon}제품, {self.years}년형, {self.inch}인치 TV')

t1 = TV('LG', 2021, 43)
t1.show()

print('-------')#------

class Circle:

    def set_radius(self, radius):
        self.radius = radius

    def get_area(self):
        return self.radius*self.radius*3.14



class Rectangle:
    
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        return self.width*self.height


class Triangle:
    
    def set_size(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        return self.width*self.height/2

circle = Circle()
circle.set_radius(5)
print('넓이 :', circle.get_area()) 

rec = Rectangle(10, 5)
print('넓이 :', rec.get_area())

tri = Triangle()
tri.set_size(6, 8)
print('넓이 :', tri.get_area())