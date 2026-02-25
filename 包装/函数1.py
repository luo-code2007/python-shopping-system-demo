from ctypes.wintypes import tagRECT

# def login(a,b):
#
#     if a == "root" and b == "123":
#         print("登录成功")
#     else:
#         print("登录失败")
#
# username = "root"
# password = "123"
# # login(username,password)
# #
#
# def user_info(a,b,c):
#     print(f"我的姓名是{a},年龄是{b},性别是{c}")
# user_info("罗越",18,"男")#位置传参
# user_info(a="罗越",b=18,c="男")#关键字传参
# #先位置传参再关键字传参，
#
#
# for i in range(1,10):
#     a=10
# print(a)#全局作用域
#
#
# def fn1():
#     print(s)
# s=10
# print(s)
#
#
# def sum(*a):
#     print(a)
# sum(1,2,3,5,)#元组生产式
#
# def sum(**a):
#     print(a)
# sum(a=1,b=2,c=3)#字典生产式
#
# def asd(*a,**b):
#     print(a)
#     print(b)
# asd(1,2,3,a=10,b=60)#万能生产式，先位置传参，再关键字传参
#
# def ly1(*args):
#     return ly1(a)
# print(ly1(1, 2, 3))
#函数的高阶用法
#1， def fn():
#     print("ly")
# f=fn
# f()

# ly=print
# ly("我叫罗越")

#函数的高级用法、
#2， def fn():
#     print("我是罗越")
# def fn1(x):
#     print(x,type(x))
#     x()
# fn1(fn)
#
# def add():
#     print("你好")
#     return add
#
#
# print(add()()())
#函数的高级用法
#3，def fn():
#     print("hello word")
#     def fn1():
#         print("罗越")
#     return fn1
# fn1=fn()
# fn1()

#函数的高级用法
#4，def fn():
#     print("你好")
#     return "你好罗越"
# a=1
# b=2
# list=[a,b,fn,fn()]
# print(list)



#
# def ly():
#     print("罗越")
#     def zgh():
#         print("张桂花")
#         return 42
#     return zgh
# zgh=ly()
# ly()
# # zgh()
# def add(a,b):
#     return a+b
# ly=lambda a,b:a+b
# print(ly(1, 2))
#
# mz=lambda a,c:a*c
# print(mz(5, 6))
# print(abs(-60))#取绝对值
# print(round(5.6))#四舍六入，五取偶
#
# def add(a,b,x):
#     return x(a)+x(b)
# def dex(x):
#     return -x
#
# print(add(1.5,-8.5,dex))#abs实现绝对值或四舍五入的算法,实现相反数的加减算法
# print(add(1.5,5.4,lambda x:x**2))#实现相反数的加减算法
#
# #第一个高阶函数map(函数func，序列sep)遍历，修改，序列
# lis=[1,2,3,4,5,"9"]
# print(list(map(int, lis)))
# #见列表中的元素转变为整型
# #方法1for循环遍历
# list1=["1","2","3","4"]
# list2=[]
# for i in list1:
#     list2.append(int(i))
# print(list2)
# #方法2高阶函数
# s=list(map(int, list2))
# print(s)
# #方法3推导式（）
# list4=[int(i) for i in list2]
# print(list4)
#filter筛选函数
# list1=[1,2,3,4,5,6]
# def fn(x):
#     # if x>=4:
#     #     return True
#     # else:
#     #     False
#     return x>=4


# print(list(filter(fn, list1)))

#推导式
# list2=[i for i in list1 if i>=4]
# print(list2)
#sorted排序函数
list1=[1,2,3,4,5,6]
def fn(x):
    return -1*x
print(sorted(list1,key=fn,reverse=True))

print("_________________________________________________________________")
# from posixpath import defpath
#
#
# def num(a, b):
#     print(a * b)
#     print(a - b)
#
#
# num(10, 8)
#
#
# def my_sum(**b):
#     print(b)
#
#
# my_sum(a=1, b=2, c=3)
#
#
# def fn():
#     print("人生苦短，我用python")
#
#
# for i in range(2):
#     fn()
#
#
# def jia(a, b):
#     print(a + b)
#
#
# jia(10, 50)
#
#
# def fn(a, b):
#     if a > b:
#         print(a)
#     else:
#         print(b)
#
#
# fn(10, 10.333)
#
#
# def fn(*args):
#     print(args)
#
#
# fn(1, 23, 9, 78)
#
#
# def fn2(**kwargs):
#     print(kwargs)
#
#
# fn2(a=51, b=79, c=78, n=96)
# def fn(*args):
#     a=1
#     for i in args:
#         a*=i
#     print(a)
# fn(1,52,6)
# # str=[15,91,78,69]
# # def average(score):
# #     print(sum(score/len(score)))
# # average(str)
# def fn():
#     print("我是fn")
# f=fn
# fn()
# f()
# daying=print
# daying("wsluoyue")
# def fn():
#     print("我是fn ")
# def fn1(k):
#     print(k)
# fn()
# fn1(fn)
# def fn():
#     print("你好")
#     return 1
# a=1
# b=2
# list1=[a,b]
# print(list)
#
# f=lambda a,b:a+b
# print(f(000, 45))
#
# abs(5)
# print(round(1.5))
# print(round(2.5))
# def fn(a,b,x):
# #     return x(a)+x(b)
#
# def fn(x,y,z=10):
#     print(x,y,z)
# fn(1,2,z=78)
# def fn1(x):
#     print(sum(x))
# fn1([1,2,3,4,5])
#
# s=print
# s("luoyue")
#
# def fn():
#     print("我是fn")
# def fn2(x):
#     x()
# fn2(fn)
# def fn():
#     print("哈哈")
#     print("嘿嘿")
#     return fn
# # fn()()()
# def fn():
#     print("sb")
#     def fn1():
#         print("luoyue")
#     fn1()
# # fn()
#
# def fn():
#     def fn1():
#         print("luo")
#         return fn1
#     fn1()
#     return fn1
# fn()()()()
#
# def fn():
#     print("nihao")
#     return 10
# x=11
# y=20
# list1=[x,y,fn,fn()]
# print(list1)


# def fn(x):
#     return x
#
# fn=lambda x:x
# print(fn(1))
#
# print(abs(-6))
# print(round(5.5))
#
# #求两个数的和
# def fn(x,y):
#     return abs(x)+abs(y)
#
#
# print(fn(1, -1))
#
# def fn(x,y,we):
#     return we(x)+we(y)
# pf=lambda p:p**2
#
#
# print(fn(-1, 2, pf))

list1=["-1","2","-3"]
# def fn(x):
#     return abs(int(x))
# print(list(map(fn, list1)))
fn=lambda x:int(x)
print(list(map(fn, list1)))



# name_list=["罗越_100","李家明_59","刘福_58"]
# fn=lambda x:x[0]

# s=[i[0] for i in name_list]
# print(s)
# print(list(map(fn, name_list)))
# s=[1,2,6.6,6.7,9,4,5]
# fn=lambda x:x>3
# def fn(x):
#     return x>3
# print([i for i in s if i > 3])
# print(list(filter(fn, s)))
# def f(x):
#     x=x.split("_")[1]
#     return int(x)
# fn=lambda x:int(x.split("_")[1])
# fn=lambda x:len(x)
# print(sorted(name_list,key=fn))
#
# list1=["小米15_1000,","苹果16_800","华为mate_60"]
# def fn(x):
#     return x.count("0")
# print(sorted(list1,key=fn))
def fn8(x):
    print(x)
    fn8(x)
fn8(1)



















