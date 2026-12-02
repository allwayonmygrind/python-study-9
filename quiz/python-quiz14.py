total = 0
n = 5
for i in range(1, n+1):
    total += i

def sum_to(n):
    if n==1:
        return 1
    return n + sum_to(n-1)

#   5 + sum_to(5-1)
#           4+sum_to(4-1)
#                 3+sum_to(3-1)
print(sum_to(5))
for i in range(1, 6):
    print(sum_to(i))

# ----
#print(2 ** 10)

def power(base, exp): # 2 , 10 2를 10번 곱해라
    if exp == 1:
        return base
    return base*power(base, exp-1)

print(power(2,10))
print(power(3,6))

#-------------

# files = ['font', '1.png', '10.jpg', '11.gif', '2.jpg', '3.png', 'table.xslx', 'spec.docx']

# file = '11.gif'
# print(file.split('.')[-1])
# file = '2026.11.11.gif'
# print(file.split('.')[-1]=='jpg', file.split('.')[-1]=='png', file.split('.')[-1]=='gif')
# print(file.split('.')[-1]=='jpg') #True


# image_files = list(filter(lambda f: f.split('.')[-1] in ['jpg', 'png', 'gif'] , files))
# print(image_files)

# image_files2 = list(filter(lambda f: f.endswith (('.jpg', '.png', '.gif')) , files))
# print(image_files2)

# ext = list(map(lambda f: f.split('.')[-1] if '.' in f else '없음', files))
# # ext = list(map(lambda f: f.split('.')[-1] if len(f.split('.')) > 1 else '없음', files))
# print(ext)

# temp = '2022.01.02.png'
# print(temp.find('.'))
# temp = 'font'
# print(temp.find('.'))

# ext = list(map(lambda f: f.split('.')[-1] if f.find('.') != -1 else '없음'))

# ----

products = [
    {'name': '노트북', 'price': 1200000, 'stock': 3},
    {'name': '마우스', 'price': 25000, 'stock': 0},
    {'name': '키보드', 'price': 89000, 'stock': 12},
    {'name': '모니터', 'price': 300000, 'stock': 5},
]

stock_products = list(filter(lambda p : p['stock'] > 0, products))

stock_products = sorted(stock_products, key = lambda p :p['price'], reverse=True)

for p in stock_products:
    print(p['name'])

total = sum(map(lambda p: p['price'] * p['stock'], products))

print(f'전체 재고 금액: {total:,}원')