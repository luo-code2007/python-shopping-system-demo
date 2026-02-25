import time
tt_ui="""
欢迎来到罗越的电脑商城
1，查看罗越的用户信息
2，查看商品信息
3，余额充值
4，购买商品
5，查看自己购买的商品
6，退出
"""
user_info={"name":"罗越","age":18,"balance":1000}
print(tt_ui)
goods={
    1:{"name":"小米15","price":500,"num":10},
    2:{"name":"苹果15","price":500,"num":10},
    3:{"name":"华为15","price":500,"num":10},
    4:{"name":"oppo15","price":500,"num":10},
    5:{"name":"vivo15","price":500,"num":10},
    6:{"name":"嘿嘿嘿","price":250,"num":1}
}
user_buygoods={}
while True:
    choice=input("请输入你要进行的操作：")
    if choice=="1":
        #查看用户信息
        print(f"用户的姓名{user_info['name']},用户的余额是{user_info['balance']},用户的年龄是{user_info['age']}")

    elif choice=="2":
        #查看商品信息
        for key,value in goods.items():
            print(f"商品id；{key}\t商品的名称：{value['name']}\t商品价格：{value['price']}\t商品库存：{value['num']}")

        pass
    elif choice=="3":
        #余额充值
        money=float(input("请输入你要充值的金额："))
        user_info["balance"]+=money
        print(f"充值成功，当前账户余额是{user_info['balance']}")
    elif choice=="4":
        #购买商品
        #输入购买的商品的id和数量
        data=input("请输入你要购买的商品编号和数量：格式（id，数量）")
        #处理采购的信息
        data_list=data.split(",")#[id,数量]
        #商品id
        goods_id=int(data_list[0])
        #购买数量
        goods_number=int(data_list[1])
        print(goods_number,goods_id)
        #判断商品是否存在
        if goods_id not in goods:
            print("商品暂无库存")
            continue
        #判断余额是否充足
        if goods_number<=goods[goods_id]['num']:
            #库存充足计算预计花费

            total_money = goods_number * goods[goods_id]['price']
            #展示交易信息
            print(f"你将要花费:{total_money},你的金额为{user_info['balance']}")
            if user_info['balance']<total_money:
                print("你的余额不足")
                continue
            else:
                #改变用户的余额
                user_info["balance"] -=total_money
                #改变商品库存
                goods[goods_id]['num']-=goods_number
                #加入购物车
                user_buygoods[len(user_buygoods)+1]={
                    "name":goods[goods_id]["name"],
                    "number":goods_number,
                    "time":time.strftime("%Y年-%m月-%d日 %H:%M:%S")
                }
                print(f"购买成功,当前的余额是{user_info['balance']}")
        else:
            print("库存不足")

    elif choice=="5":
        #查看自己购买的商品
        print(user_buygoods)
        pass
    elif choice=="6":
        print("欢迎下次光临")
        break
    else:
        print("请输入正确的指令")
        continue



