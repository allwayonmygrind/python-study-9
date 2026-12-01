#lambda01.py

def plus_ten(x):
    return x + 10

print(plus_ten(50)) #60

#람다 : 함수를 간단하게 선언

plus_ten2 = lambda x: x+10
print(plus_ten2(90)) #100

print( (lambda x: x+10)(5)) #함수선언(5) #1회성 함수 같은 개념 #15

add = lambda a, b : a + b
print(add(4, 5)) #9

#lambda 함수는 하나의 시으로 간단하게 표현
#변수선언x

# temp = lambda x: y=10 x+y 안돼는 케이스
# print(temp(5))

#다른 함수의 세부 기능을 정의해서 전달할때 주로 사용

nums = [1,2,3,4,5]

print(list(map(lambda x: x+10, nums))) #넘스를 처리해서 렌을 전부 적용하겠다

strs =['abc', 'def', 'ggggg', 'hhhhhh']
print(list(map(len,strs)))

#조건부 표현식              lambda 함수 수행 결과를 반환 (if 에 else 를 함께 사용)
print(list(map(lambda x: str(x) if x < 3 else x, nums))) #['1', '2', 3, 4, 5]

#리스트 2개 사용
a=[1,2,3]
b = [ 10 , 20 , 30 ]

#def 함수 (x, y) 함수(a, b)

print(list(map(lambda x, y: x + y , a, b))) #[11, 22, 33]

#filter
nums = [1,2,3,4,5,6,7,8,9,10]
print(list(filter(lambda n : n > 5, nums))) #[6, 7, 8, 9, 10]
print(list(filter(lambda n : n % 2 != 0, nums)))

#리스트 표현식 (컴프리헨션)
print([x for x in nums if x % 2 == 0])

#sorted 정렬시 정렬 기준 key=
words = ['banana', 'kiwi', 'apple', 'cherry']
print(sorted(words))
print(sorted(words, reverse=True))
#제일 마지막 글자 기준 정렬
print(sorted(words, key=lambda x : x[-1])) #글자의 제일 마지막꺼 기준으로 정렬

#글자수 길이 기준 정렬
print(sorted(words, key=lambda x : len(x))) #긴 순서대로 정렬
print(sorted(words, key=lambda x : len(x), reverse=True)) #짧은 순서대로 정렬

print(max(words))
print(min(words))
print(max(words, key=len))
print(max(words, key=lambda w : len(w))) #길이 기준 가장 긴거

students = [('김사장', 90), ('최사장', 95), ('이사장', 85)]

print(sorted(students))
print(sorted(students, key=lambda s :s[1])) #s의 1 인덱스 기준으로 정렬 85 90 95
print(sorted(students, key=lambda s :s[1],reverse=True))

products = [
            {'name':'노트북','price':1200000},
            {'name':'키보드','price':350000},
            {'name':'마우스','price':89000}
            ]
# print(sorted(products)) 얘는 안됨 오류뜸
print(sorted(products, key=lambda p : p['price']))
print(min(products), key=lambda p : p['price'])

product = min(products), key=lambda p : p['price']
print(product)
print(product['name'])
print(product['price'])
