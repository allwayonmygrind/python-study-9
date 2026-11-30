eng = input('영어 문장을 입력하시오 : ')
eng = eng.lower()

engDict = {}

for i in eng:
    if i.isalpha():
        if i in engDict:
            engDict[i] +=1 
        else :
            engDict[i] = 1
print(engDict)

engSort = sorted(engDict.items(), key=lambda x: x[1], reverse=True)

for i in engSort[:3]:
    print({i})

# ------
# maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}

# total = 0

# for i in maria.values():
#     total += i

# avr = total/len(maria)

# print(f'평균은 : {avr} 입니다.')

# nine = {key:value for key, value in maria.items() if value >= 90}
# print(nine)

#-----

# inters = input('관심사를 입력해주세요1 : ').split(',')
# inters2 = input('관심사를 입력해주세요2 : ').split(',')
# setInters = set(inters)
# setInters2 = set(inters2)

# gyo = setInters&setInters2
# print('공통 관심사 :', gyo)

# total = setInters|setInters2
# print('전체 관심사 :', sorted(total))

# ------

# words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}

# while True:
#     eng = input('영단어를 입력하세요 : ')

#     if eng == 'q':
#         print('전체 단어장', words)
#         break
    
#     if eng in words:
#         print(words[eng])
#     else :
#         kor = input('뜻을 입력하시오 : ')
#         words[eng] = kor
