import lotto

win = lotto.make_numbers()
print('1등 당첨 번호 : ', win)

for i in range(5):
    my = lotto.make_numbers()
    result = lotto.check(my, win)
    print('내가 뽑은 번호 : ',my, '일치하는 갯수 : ', result)
    if result == 3:
        print('5천관')
    elif result == 4:
        print('5만관')
    elif result > 4:
        print('1명박!!!!!!!')