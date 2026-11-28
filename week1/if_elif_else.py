#if_elif_else
score = int(input("请输入你的分数："))

if score < 0 or score > 100:
    print("成绩无效")
elif score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
    100
else:
    print("D")

#奇偶判断
a = int(input("请输入一个整数："))

if a % 2 == 0:
    print("偶数")
else:
    print("奇数")

#闰年判断
year = int(input("请输入年份："))

if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print(year,"是闰年")
else:
    print(year,"不是闰年")
#用户登录
username = input("请输入用户名:")
password = input("请输入密码:")
if username == "admin" and password == "1234546":
    print("登录成功")

#年龄判断
age = int(input("请输入年龄:"))

if age < 18 or age > 70:
    print("不能学驾照")
