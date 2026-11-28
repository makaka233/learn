#字符串输入与类型变换
name=input("请输入姓名：")
print("你好，",name)
age=int(input("请输入年龄："))
print("你今年",age,"岁了")
print(age)

#字符串与整数拼接
print("你今年"+str(age)+"岁了")
#print("你今年"+age+"岁了") print输出不能混搭，input输入的内容都是字符串str类型，age是int类型，不能使用 + 拼接
b=name+str(age)
print(b)

#四则运算与输出
x=int(input("请输入第一个数字："))
y=int(input("请输入第二个数字："))
print("和:",x+y)
print("差:",x-y)
print("积:",x*y)
print("商:",x/y)

#round函数保留整数--下取整
h=float(input("请输入身高:"))
w=float(input("请输入体重:"))
bmi=w/(h*h)
print("你的bmi为:",bmi)
print("你的bmi为:",round(bmi))

#两种字符串的凭借方法尝试
name="hqs"
age=1000000000000000
print("my name is"+ name+" my age is"+str(age))
print("my name is",name,"my age is",age)