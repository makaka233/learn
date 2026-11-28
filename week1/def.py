def say_hello():
    print("hello")
say_hello()
def add_1(a,b):
    c=a+b
    print("a + b = ",c)
a=int(input("输入a"))
b=int(input("输入b"))
add_1(a,b)

def add_2(a,b):
    return a+b
print(add_2(1,2))

def greet(name,greating="hello"):
    return f"{name},{greating}"
print(greet("小明"))
print(greet("傻逼","你好"))