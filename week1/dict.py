person = {
    "name" : "hqs",
    "age" : 23,
    "height" : 1.73
}

print(person)
print(type(person))
print(person["name"])
print(person["age"])
person["name"] = "adad"
print(person["name"])

person["brthday"] = 10.1
print(person)
del person["brthday"]
print(person)

a = person.pop("name")
print(a)
print(person)

d = {"name": "小明", "age": 18}

print(d.get("name"))        # 小明
print(d.get("height"))      # None
print(d.get("height", 0))   # 指定该值为0，但并不改动字典内容
print(d)
print("age" in d)           # True
print("height" in d)        # False

llll = {
    "数学" : 150,
    "英语" : 133,
    "语文" : 111,
    "地理" : 100,
}
a = input("请输入查询的课程：")
if a in llll:
    print(llll.get(a))
else:
    print("没有这门课")

xll = {
    "a" : 1,
    "b" : 2,
    "c" : 3
}

for i in xll:
    print(i)
for i in xll.keys():
    print(i)
for i in xll.values():
    print(i)
for i,k in xll.items():
    print(i,k)


dist = {
    "a" : 123456,
    "b" : 156556,
    "c" : 546654,
    "d" : 545534,
}

while True:
    print("1 添加  2 查询  3 删除  4 退出")
    x = input("选择：")
    if x == "1":
        name = input("请输入添加的姓名")
        number = input("请输入电话号码")
        dist[name] = number
    elif x == "2":
        name = input("请输入查询的姓名")
        if name  in dist:
            print(dist[name])
        else:
            print("不存在")
    elif x == "3":
        name = input("请输入删除的姓名")
        del dist[name]
        print("已删除")
    elif x == "4":
        break
    else :
        print("输入非法")
    