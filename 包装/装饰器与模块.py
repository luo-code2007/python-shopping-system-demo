# def make_counter():
#     count=0
#     def counter():
#         nonlocal count#升作用域
#         count+=1
#         return count
#     return counter
# conter1=make_counter()
# print(conter1())
# print(conter1())
# conter2=make_counter()
# print(conter2())
# print(conter2())
# print(conter2())

#装饰器
#需求：开发一个foo函数，功能输出foo
# def foo():
#     print("foo...")
# foo()
#需求扩张：增加一个功能，使foo函数在执行到最后的时候输出运行时间
# import time
# def inner(func):
#     strat = time.time()
#     end = time.time()
#     print(f"时间是{end - strat}秒")
#
#     def show_time(func):
#         strat = time.time()
#         func()
#         end = time.time()
#         print(f"时间是{end - strat}秒")
#     return inner
# foo=show_time(foo)
# foo()
#
# from demo import *
# print(a)
# print(locals())
# print(__name__ )
# import pprint
def introduce(x):
    def inner(*args,**kwargs):
        print(f"我是{x.__name__}")#扩展功能
        return x(*args,**kwargs)
    return inner
@introduce
def add(x,y):
    return x+y


print(add(2, 3))

from math import *























