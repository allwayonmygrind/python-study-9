
# while True:
#     inp = input('계산식 입력(ex 1 + 3)(q:종료) : ') # 1 + 3

#     if inp == 'q':
#         print('종료합니다')
#         break

#     try:
#         x, op, y = inp.split()
#         x = int(x)
#         y = int(y)

#         if op == "+":
#             result = x + y
#         elif op == '-':
#             result = x - y
#         elif op == '*':
#             result = x * y
#         elif op == '/':
#             result = x / y
#         else:   # + - * / 연산자가 아니면
#             raise ValueError('지원하지 않는 연산자')
            


#         print(f'{x}{op}{y}={result}')
#     except ValueError as e :
#         # print(type(e))
#         if e.args[0] == '지원하지 않는 연산자':
#             print(e)
#         else:
#             print('숫자를 입력하세요')

#     except ZeroDivisionError:
#         print('0으로 나눌 수 없습니다')

#     except Exception as e:
#         print(e)
#         print(type(e))
#         print(type(e).__name__)

"""
class UnsupportedOperatorError(Exception)
    def __init__(self):
        super().__init__('지원하지 않는 연산자')
"""

#---------------------------------------

import random

def make_numbers(count = 6):
    # 1 ~ 45 중에 랜덤
    # random.randint(1, 45)

    return  sorted(random.sample(range(1,46), 6)) # 1 ~ 45 중에 6개 뽑기


# print(make_numbers())


# - check(my, win) : 맞은 개수 반환

def check(my, win):

    my = set(my)
    win = set(win)
    result = my&win
    
    # print(result)
    # print(len(result)) #겹치는 갯수

    return len(result)
    count = 0
    for n in my:
        if n in win:
            count+=1
    return count

# print(check([2,11,12,33,35,38], [10, 11, 26, 33, 37, 43]))

