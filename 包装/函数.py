#列子1
word=["apple","banana","cherry","blueberry"]
#高阶函数
def fn1(x):
    return len(x)
print(sorted(word, key=fn1,)[::-1])
#直接sorted函数
print(sorted(word, key=len, reverse=False))



#列子2
name=["lucy","lilei","luoyue"]
#列表生成式
name1=[i+"_sb" for i in name]
print(name1)
#高阶函数map()
def fn(x):
    return x+"_sb"
print(list(map(fn, name1)))
#高阶函数匿名函数使用
name2=list(map(lambda x:x+"sb",name))
print(name2)



#列子3
s="1 3 5 7 9"
s1=s.split()
#推导式
mu=[int(i) for i in s1]
print(sum(mu))
#高阶函数
sum_list=list(map(int, s1))
print(sum(sum_list))



#列子4
list1=[-1,3,-3,4,-5,6,-7,8,9,-10]
#列表生成式
s1=[i for i in list1 if i>0 and i%2==0]
print(s1)
#高阶函数匿名函数
list2=list(filter(lambda x:x>0 and x%2==0,list1))
#高阶函数
def fn(x):
    return x>0 and x%2==0
list3=list(filter(fn,list1))
print(list3)

def f():
    x=10
    def fn():
        print(x)
    return fn
f()



