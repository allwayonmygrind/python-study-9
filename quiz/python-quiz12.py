text = 'Hello'

for i in range(len(text)-1):
    print(text[i:i+2])

# -------

sen = input('문장을 입력하세요 : ')
n = int(input('숫자를 입력하세요 : '))

w = sen.split()

for i in range(len(w) - n + 1):
    print(' '.join(w[i:i+n]))

# -------
with open('words.txt', 'w', encoding='utf-8') as f:
    f.write('apache\ndecal\ndid\nneep\nnoon\nrefer\nriver\n')

with open('words.txt', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip('\n')

        if line == line[::-1]:
            print(line)

