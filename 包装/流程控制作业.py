#第一题
# s=int(input("请输入一个整数："))
# if s >0:
#     print("是整数")
# elif s == 0:
#     print("是零")
# else:
#     print("是负数")
#第二题
# h=float(input("请输入你的身高(M)："))
# weight=float(input("请输入你的体重(KG)："))
# bmi=weight/h**2
# if bmi <18.5:
#     print("过轻")
# elif bmi < 25:
#     print("适中")
# elif bmi <30:
#     print("肥胖")
# else:
#     print("非常肥胖")
#第三题
# s=int(input("请输入一个数："))
# if s%2==0:
#     print("偶数")
# else:
#     print("奇数")
#第四题
# i = 0
# while i < 3:
#     l = input("请输入你的账号：")
#     m = input("请输入你的密码：")
#     if l==""or m=="":
#         print("账号密码不能为空")
#
#         continue
#     if l == "root" and m == "123456":
#         print("登录成功")
#         break
#     else:
#         print("登录失败")
#         i += 1
#         print("登录的第", i, "次")
#         if i == 3:
#             print("账号冻结")
#Day2第一题
#方法一
# sum=1
# for i in range(1,101):
#     sum*=i
# print(sum)
#方法二
# i=1
# sum=1
# while i <=100:
#     sum*=i
#     i+=1
# print(sum)
#第二题
# print(list(range(1, 101)))