#함수

#함수정의 def 함수명():

def hello():
    print('hello world!')

#함수호출
hello()
hello()

# bye() 함수의 정의 이전에서 호출 할 수 없다
def bye():
    print('byebye~')

bye()

def empty(): #빈 함수
    pass #함수를 비워두려면 pass를 넣어둬라

def add(a, b):    #매개변수(parameter) 있는 함수
    print(a + b)

add(10, 20) #30              #인수(argument)
add(1.5, 2.5) #4.0
add('안녕', '하세요') #안녕하세요
# add(50, "원") 오류!!!!!!!!!!!!!!!!! or str(50)으로하면 작동함


def multiply(a, b):
    '''a, b 두수를 곱해서 출력하는 함수''' #docstring 함수 설명 (함수 첫줄 문자열)
    print(a * b)

multiply(3, 5)
print(multiply.__doc__)#함수 설명이 출력됨 #a, b 두수를 곱해서 출력하는 함수
help(multiply) #해당에 함수에 대한 정보를 출력해줌

#return 존재하는 함수
def add2(a, b):
    return a+b

r1 = add2(10, 20)
print(r1) #30
print( add2(10,20)+ 50) #80 #이런식으로 바로도 가능하다

r2 = add(5, 6)
print(r2) #None return이 없는 경우


#함수 내부에서 return은 바로 반환하고 함수를 종료

def check(n):
    if n < 0:
        return '음수'

    print(n)
    return '0 또는 양수'
    print(n, 'return 뒤') #리턴을 해버리면 바로 끝나기 때문에 이 코드는 실행될 수 없다

print(check(-5), check(10))

# 값 여러개 반환
def add_sub(a, b):
    return a+b, a-b

print(add_sub(5, 3))
add, sub = add_sub(5,3)
print(add, sub)


#함수 호출
#해당 함수 실행으로 이동 -> 함수 실행이 모두 끝 -> 함수를 호출했던 위치로 돌아와서 이어서 실행

def mul(a, b):
    c = a*b
    return c

def add_mul(a, b):
    c = a + b
    d = mul(a, b)
    return c, d

print(add_mul(4, 6))

# BMI 지수 계산 함수
def bmi(weight, height_cm):
    h = height_cm / 100
    return round(weight / (h*h),1)

print(bmi (77,173))