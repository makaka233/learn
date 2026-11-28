#range是一个函数，返回一个可迭代对象，包含start，stop，step
a = range(5)
print(a)
print(type(a))
print(list(a))

#for循环是遍历可迭代对象
for i in range(5):
    print(i)

for i in range(1,6):
    print(i)

for i in range(2,11,1):
    print(i)

for i in range(10,0,-1):
    print(i)
#模拟for i in range(3)的迭代器
r = range(3)
i = iter(r)
print(next(i))
print(next(i))
print(next(i))

#累加
fff= 0
for i in range(1,100):
    fff =fff + i
print(fff)
plus = 0
for i in range(1, 100):
    if i % 2 == 0:
        plus = plus+i
print(plus)

#嵌套
for i in range(1,10):
    for j in range(1,10):
        print(i,"乘",j,"=",i*j,end=" ")
    print()

#while与break
n = 0
i = 1
while i <=10:
    n = n + i
    i = i +1
print(n)


while True:
    q = input("请敲击键盘：")
    if q == "q":
        break
    print("你敲击了：",quit)

#break与continue
for i in range(10):
    if i==3:
        break
    print(i)

for i in range(10):
    if i==2:
        continue
    print(i)

fff = 0
count = 0
while True:
    n = input("请输入数字，输入 sum 求和：")
    if n == "sum":
        break
    try:
        num = int(n)
    except ValueError:
        print("请输入数字或 sum")
        continue
    fff = fff + num
    count = count + 1
if count > 0:
    print("和为：",fff)
    print("平均为：",fff/count)
else:
    print("没有输入数字")