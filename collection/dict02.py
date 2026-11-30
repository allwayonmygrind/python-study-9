x = {'a':10, 'b':20}

x['c'] = 30
x['a'] = 11

print(x)

#추가 수정 함수
x.setdefault('d') #value None으로 나옴
x.setdefault('e',50)
x.setdefault('c',33) #이미 해당하는 키가 있어서 추가/변경되지 않음

print(x) #{'a': 11, 'b': 20, 'c': 30, 'd': None, 'e': 50}

x.update(a=111) #값 수정
x.update({'b':22, 'c':36}) #값 여러개 수정
print(x) #{'a': 111, 'b': 22, 'c': 36, 'd': None, 'e': 50}

#삭제
print(x.pop('a')) # 111 이라고 뜬다 해당하는 키의 값을 출력함
print(x) #{'b': 22, 'c': 36, 'd': None, 'e': 50}
print(x.pop('j', 0)) #해당 키 값이 없는 경우, 뒤에 있는 default 값으로 출력 > 0
print(x) #{'b': 22, 'c': 36, 'd': None, 'e': 50}
del x['e']
print(x) #{'b': 22, 'c': 36, 'd': None}

#key, value 접근

x = {'a':10, 'b':20, 'c':30, 'd':40}
print(x.keys()) #키 값을 반환
print(x.values()) #벨류 값을 반환
print(x.items()) #키와 벨류 둘다 반환
print(list(x.keys())) #키를 튜플로 만들수 있음

for key in list(x.keys()):
    print(f'{key} : {x[key]}')
# a : 10
# b : 20
# c : 30
# d : 40

#반복문으로 dict 접근
for key in x: #기본으로 키 값을 반복함
    print(key)

# for key, value in x:
    # print(key, value) #이건 안됨
for key, value in x.items():
    print(key, value) #이건 됨
# a 10
# b 20
# c 30
# d 40

for value in x.values():
    print(value, end=' ')
print() #10 20 30 40 

#딕셔너리 표현식
keys = ['a', 'b', 'c', 'b']
d1 = {key:0 for key in keys}
print(d1)#{'a': 0, 'b': 0, 'c': 0}

d2 = {key:value for key, value in x.items() if value >= 20}
print(d2)

d3 = {key:value for key, value in x.items() if value >= 20}
print(d3)

text = 'banana apple banana kiwi apple banana'
counter = {}
for word in text.split():
    if word in counter:
        counter[word] +=1 #기존에 단어가 있으면 +1
    else :
        counter[word] = 1
print(counter)

counter2 = {}
for word in text.split():
    counter2[word] = counter2.get(word, 0) + 1     #get (키 값, default 값)

print(counter2)

replace_text = text.replace(' ','')
print(replace_text) #bananaapplebananakiwiapplebanana

counter3 = {}
for s in replace_text:
    # print(s) 
    counter3[s] = counter3.get(s, 0) + 1 #{'b': 3, 'a': 11, 'n': 6, 'p': 4, 'l': 2, 'e': 2, 'k': 1, 'i': 2, 'w': 1}
print(counter3)

#값 기준 정렬
print(sorted(counter.items(), key=lambda kv:kv[1], reverse=True)) # [('banana', 3), ('apple', 2), ('kiwi', 1)]

#중첩
terrestrial_planet = {
    'Mercury': {'mean_radius': 2439.7, 'mass': 3.3022E+23, 'orbital_period': 87.969},
    'Venus': {'mean_radius': 6051.8, 'mass': 4.8676E+24, 'orbital_period': 224.70069},
    'Earth': {'mean_radius': 6371.0, 'mass': 5.97219E+24, 'orbital_period': 365.25641},
}

print(terrestrial_planet['Earth']['orbital_period']) #365.25641
for key, value in terrestrial_planet.items():
    print(key, value)
# Mercury {'mean_radius': 2439.7, 'mass': 3.3022e+23, 'orbital_period': 87.969}
# Venus {'mean_radius': 6051.8, 'mass': 4.8676e+24, 'orbital_period': 224.70069}
# Earth {'mean_radius': 6371.0, 'mass': 5.97219e+24, 'orbital_period': 365.25641}
    print(value['mean_radius'], value['mass'])
#2439.7 3.3022e+23
#6051.8 4.8676e+24
#6371.0 5.97219e+24

users = [
    {'name':'홍길동', 'age':25},
    {'name':'단군', 'age':900}
]

print(users[0]['age']) #25

for u in users:
    print(u['name'], u['age'])
#홍길동 25
#단군 900

#복사
print(x)

y = x 
z = x.copy()
x['a'] = 99
print(x, y, z) # {'a': 99, 'b': 20, 'c': 30, 'd': 40} {'a': 99, 'b': 20, 'c': 30, 'd': 40} {'a': 10, 'b': 20, 'c': 30, 'd': 40}

x = {'a':10, 'b':20, 'c':30, 'd':[40,50]}

y = x
z = x.copy()

x['d'][0] = 444
print(x, y, z)
#{'a': 10, 'b': 20, 'c': 30, 'd': [444, 50]} {'a': 10, 'b': 20, 'c': 30, 'd': [444, 50]} {'a': 10, 'b': 20, 'c': 30, 'd': [444, 50]}

import copy

x = {'a':10, 'b':20, 'c':30, 'd':[40,50]}

y = x
z = x.copy()
q = copy.deepcopy(x)

x['d'][0] = 444
print(x, y, z, q)
