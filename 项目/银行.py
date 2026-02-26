balance=10000
password="123456"
import sys

counter =0

while counter <3:
    ps =input("请输入密码")
    if ps == password:
        print("登录成功")

        break
    else:
        print("密码错误")
        counter+=1
else:
    print("三次密码输入错误，程序退出")
    sys.exit()
while True:
    #存款，修改密码,查询余额，退出系统
    print("1,存款  2，取款  3，修改密码  4，查询余额  5，退出系统")
    choice =input("请选择（1/2/3/4/5）:")

    if choice =="1":
       num=eval(input("请输入存款金额:"))
       balance+=num
       print("存款成功")
    elif choice =="2":
        num =int(input("请输入取款金额:"))
        if num>balance:
            print("账户余额不足，取款失败")
        else:
            balance-=num
            print("取款成功")
    elif choice =="3":
        ps =input("请输入原密码:")
        if ps ==password:
            ps1=input("请输入新密码:")
            ps2=input("请再次输入新密码:")
            if ps1==ps2:
                print("密码修改成功")
            else:
                print("密码修改失败")
        else:
            print("密码输入错误，密码修改失败")

    elif choice =="4" :
        print(f"当前余额是{balance}元")

    elif choice =="5":
        print("感谢使用，程序退出")
        break
    else:
        print("选择错误，请重新输入")