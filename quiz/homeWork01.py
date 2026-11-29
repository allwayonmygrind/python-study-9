
while True :

    psWd = input('비밀번호를 입력하세요 : ')
    pwInt = 0
    pwStr = 0
    pwDict = {}

    for i in psWd:
        if i.isdigit() == True:
            pwInt += 1
    
    for i in psWd:
            if 'a' <= i <= 'z' or 'A' <= i <= 'Z':
                    pwStr += 1
    
    if len(psWd) < 8:
        pwDict['eight'] = '최소 8자 이상이어야합니다.'
    
    if psWd.find(' ') >= 0:
        pwDict['space'] = '공백을 포함할 수 없습니다.'

    
    if pwInt < 1 :
        pwDict['int'] = '최소 1개 이상의 숫자를 포함해야합니다.'
    
    if pwStr < 1:
        pwDict['str'] = '최소 1개 이상의 영문자를 포함해야합니다.'

    for i in pwDict:
        print(pwDict[i])

    if not pwDict:
        print('사용 가능한 비밀번호입니다.')
        break

# ----

s = 'Python is fun. Python is easy! Learning python is FUN?'

for i in '.,!?':
    s = s.replace(i, '') 

s = s.lower()

words = s.split()

wordDict = {}

for word in words :
    if word in wordDict:
        wordDict[word] +=  1
    else:
        wordDict[word] = 1

for word in wordDict:
    print(f'{word}, {wordDict[word]} 번')

maxword = ''
maxCount = 0

for word in wordDict:
    if wordDict[word] > maxCount:
        maxword = word
        maxCount = wordDict[word]

print(f'가장 많이 나온 단어 : "{maxword}" 이며 횟수는 : {maxCount}번')

# -----------

n = int(input('숫자를 입력하세요 : '))
primeList = []

for i in range(2, n + 1):
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        primeList.append(i)

print(primeList)
print('소수의 개수:', len(primeList))

# -----------


# 1. 3행 5열 좌석 만들기
seats = [
    ['O', 'O', 'O', 'O', 'O'],
    ['O', 'O', 'O', 'O', 'O'],
    ['O', 'O', 'O', 'O', 'O']
]

# 2. 좌석 예약
while True:
    command = input('예약할 좌석 (행 열), 종료는 q : ')

    if command == 'q':
        break

    row, col = map(int, command.split())

    if row < 1 or row > 3 or col < 1 or col > 5:
        print('없는 좌석입니다.')
        continue

    if seats[row - 1][col - 1] == 'X':
        print('이미 예약된 좌석입니다.')
        continue

    seats[row - 1][col - 1] = 'X'
    print(f'{row}행 {col}열 예약 완료')

print('--- 최종 좌석표 ---')

emptyCount = 0

for i in range(3):
    print(f'{i + 1}행:', ' '.join(seats[i]))

    for seat in seats[i]:
        if seat == 'O':
            emptyCount += 1

print('남은 좌석:', emptyCount)

# ---------


mon = ['김철수', '이영희', '박민수', '최지우', '정하늘']
tue = ['이영희', '최지우', '한별', '김철수', '오세훈']

both = []
monOnly = []
tueOnly = []
allStudents = []

for name in mon:
    if name in tue:
        both.append(name)
    else:
        monOnly.append(name)

for name in tue:
    if name not in mon:
        tueOnly.append(name)

for name in mon:
    if name not in allStudents:
        allStudents.append(name)

for name in tue:
    if name not in allStudents:
        allStudents.append(name)

print('이틀 모두:', both)
print('월요일만:', monOnly)
print('화요일만:', tueOnly)
print('출석한 학생 수:', len(allStudents))
