

#매개변수
def print_numbers(a, b, c):
    print(a)
    print(b)
    print(c)

print_numbers(10, 20, 30)

list1 = [10, 20, 30]

print(list1)# [10, 20, 30]
print(*list1) # 언패킹  *를 붙이면 리스트 포장을 풀기 10 20 30

print_numbers(*list1)
#10
#20
#30

#가변 인수 : 인수 갯수를 모를 때 1, 2, n....
def print_all(*args):
    print(args, type(args))
    for arg in args:
        print(arg, end=' ')
    print()

print('------')

print_all(10) #(10,) <class 'tuple'>
print_all(10, 20, 30) #(10, 20, 30) <class 'tuple'>
print(*list1) #[10,20,30] -> 10, 20, 30

#매개변수로 넘어온 모든 숫자의 총합
def total(*nums):
    sum = 0
    for num in nums:
        sum = sum + num
    return sum

print( total(10,20))
print( total(10,20,30,40,50))

#키워드 인수
def personal_info(name, age, address):
    print('이름:', name)
    print('나이:', age)
    print('주소:', address)

personal_info('가이름', 25, '성정동')
personal_info(name='가이름', age=25, address='성정동') #지정한 이름의 매개변수로 전달

# 딕셔너리 언패킹 ** 포장 풀기

x = {'name':'홍길동', 'age':30, 'address':'중앙동'}

print(x)
# print(**x)
personal_info(**x) #age =30, address='청담동', name ='나이름'
# 이름: 홍길동
# 나이: 30
# 주소: 중앙동

def personal_info2(**kwargs): #가변인수로 전달맞아서 딕셔너리 형태로 활용
    for key, value in kwargs.items():
        print(key, value)

personal_info2(age=30, address='청담동',name='니이름')
personal_info2(age=30, address='청담동')
personal_info2(age=30)

personal_info2(kg=30, location='청담동',nick='니이름')

# 매개변수 기본값 지정
def greet(name, msg):
    print(name, msg)

greet("홍길동", '안녕')
# greet("홍길동") 오류

# 기본값 매개변수를 뒤로
# def greet2(msg = '안녕하세요', name): 기본값이 없는 매개변수가 기본 값이 있는 매개변수 뒤로 갈 수  없다 / 오류뜸 
    # print(name,msg)

# greet2('고길동') 

#     가변인수   키워드지정인수    sep,end 기본값 설정된 상태
print(1,2,3,4, sep='-', end=" ")

def price_discount(price,rate=0.1,coupon=0): #기본값 0.1 0 지정해준거임
    return price - (price*rate) - coupon

print(price_discount(10000))
print(price_discount(10000, 0.2))
print(price_discount(10000, 0.2, 500))
print(price_discount(10000, coupon=1500))