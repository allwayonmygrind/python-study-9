n = int(input('홀짝 판별기 | 정수를 입력하시오 : '))

def is_even(n):
    if n%2 == 0:
        print('짝수 : ', n)
    else :
        print('홀수 :', n)

is_even(n)

# -------

h = list(map(int,input('숫자를 입력하시오 : ').split()))

def get_stats(n):
    sum = 0
    maxi = n[0]
    mini = n[0]
    
    for i in n:
        sum = sum+i

    avr = round(sum/len(n))

    for i in n:
        if i > maxi:
            maxi = i

    for i in n:
        if i < mini:
            mini = i

    return mini, maxi, avr

print(get_stats(h))

# -----------

hour = int(input('시간을 입력하시오 : '))

def get_meal(h):

    if 6 <= h <= 10:
        return('아침')
    elif 11 <= h <= 14:
        return('점심')
    elif 17 <= h <= 20:
        return('저녁')
    elif 21 <= h <= 23:
        return('야식')
    else:
        return('금식')

print(get_meal(hour))

# -------------

scores = map(int,input('점수를 입력하시오 : ').split())

def average(*scores, digits=1):

    total = 0
    
    for i in scores:
        total = total + i

    avr = total / len(scores)

    return round(avr, digits)
print(average(*scores))