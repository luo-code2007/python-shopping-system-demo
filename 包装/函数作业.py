# from tkinter.font import names
#
#
# def s():
#     print("人生苦短，我选python")
# s()
#
# def jia(a,b):
#     return a+b
#
#
# print(jia(1, 5))
#
# def ja(a,b):
#     print(a+b)
# ja(1,2)
#
# def max(a,b):
#     if a>b:
#         print(a)
#     else:
#         print(b)
# max(12,12.5)
#
# def fn1(*args):
#     print(args)
# fn1(1,2,3,4,6)
#
# def fn2(**kwargs):
#     print(kwargs)
# fn2(a=5,n=6)
#
# def fn3(*args):
#     a=1
#     for i in args:
#         a*=i
#     print(a)
#
# fn3(1.5,3)
# score=[74,86,92,58,61]
# def average(score):
#     print(sum(score)/len(score))
# average(score)
#
# names=["luoyue","luoxiaojiang","zhangguihua"]
# s=[i+"_sb" for i in names]
# print(s)
#
# def fn7(x):
#     return x+"_sb"
#
#
# print(list(map(fn7, names)))
# print(list(map(lambda x: x + "_sb", names)))
#
# s1="1 2 3 4 5 6"
# s1=s1.split()
# s1=list(map(int,s1))
# print(s1)
# s2=[int(i)for i in s1]
# print(sum(s2))


def outer():
    x=10
    def ineer():
        print(x)
    return ineer





