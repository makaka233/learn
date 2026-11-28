a =  [10,20,30,40,50,60,70]
print(a)
print(type(a))
print(len(a))

print(a[1])
print(a[-1])
print(a[1:3])
print(a[:3])
print(a[3:])
print(a[::2])
print(a[::-1])

b = [5,10,15,20,25,30]
print(b[1:3])
print(b[::2])
print(b[-1])
print(b[::-1])

a.append(199)
print(a)
a.insert(1,99)
print(a)
a.remove(99)
print(a)
x = a.pop()
print(x)
print(a)
y = a.pop(1)
print(y)
print(a)
a[2] = 1564654564
print(a)
del a[2]
print(a)

scores = [88, 76, 95, 60, 72]

total = 0
for s in scores:
    total = total + s
print("平均：", total / len(scores))

print("最高：", max(scores))
print("最低：", min(scores))
print("总和：", sum(scores))
print("排序后：", sorted(scores))
print("原列表：", scores)

a = [1, 2, 3, 4, 5]

squares = [x * x for x in a]
print(squares)  # [1, 4, 9, 16, 25]

evens = [x for x in a if x % 2 == 0]
print(evens)    # [2, 4]

num = []
i=0
for i in range(5):
    num.append(float(input("请输入数字：")))
print(num)

print(sum(num))
print(max(num))
print(min(num))
print(sum(num)/len(num))

a = 0
for i in num:
    if i%2 == 0:
        a = a+1
print(a)

for i in num:
    if i > sum(num)/len(num):
        print(i)