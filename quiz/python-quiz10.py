fileDire = 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe'.split('\\')

print(fileDire)

peIndex = fileDire.index('python.exe')

print(fileDire[peIndex])

#---------------

soobin = input('문장을 입력하시오 :')

sbLen = len(soobin.replace(' ',''))
print(f'공백을 제외한 글자 수는 : {sbLen}개')

soobin = soobin.split()

soIdx = {}

for i in soobin:
    if i in soIdx:
        soIdx[i] += 1
    else:
        soIdx[i] = 1

print(f'단어의 개수는 : {len(soIdx)}번')

theC = 0

for i in soobin:
    if i == 'the' or i == 'THE':
        theC +=1

print(f'the가 나온 횟수는 : {theC}')

#-------

number = input('전화번호를 입력해주세요 : ').split('-')

print(number[0] + '-****-' + number[2])

#--------

products = input('상품명과 가격을 입력해주세요 : ').split(',')

productList = []

for i in products:
    productList.append(i.split(':'))

productDict = dict(productList)
print(productDict)

total = 0

for name, price in productDict.items():
    price = int(price)
    total += price

    print(f'{name:<10}{price:>10,}원')

print('-' * 24)
print(f'{"합계":<10}{total:>10,}원')