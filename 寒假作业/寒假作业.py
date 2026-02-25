# 1学生成绩计算器
# def student_grade_calculator():
#     students = []
#     for i in range(5):
#         name = input(f"请输入第{i + 1}个学生的姓名：")
#         score1 = float(input("请输入第1门课成绩："))
#         score2 = float(input("请输入第2门课成绩："))
#         score3 = float(input("请输入第3门课成绩："))
#         avg = (score1 + score2 + score3) / 3
#         students.append({"姓名": name, "成绩1": score1, "成绩2": score2, "成绩3": score3, "平均分": avg})
#     # 打印成绩单
#     print("\n===== 学生成绩单 ======================================================")
#     print(f"{'姓名':<10}{'成绩1':<8}{'成绩2':<8}{'成绩3':<8}{'平均分':<8}")
#     for s in students:
#         print(f"{s['姓名']:<10}{s['成绩1']:<8.1f}{s['成绩2']:<8.1f}{s['成绩3']:<8.1f}{s['平均分']:<8.1f}")
#     # 找出最高分和最低分
#     all_scores = []
#     for s in students:
#         all_scores.extend([s["成绩1"], s["成绩2"], s["成绩3"]])
#     print(f"\n所有成绩中的最高分：{max(all_scores):.1f}")
#     print(f"所有成绩中的最低分：{min(all_scores):.1f}")


# student_grade_calculator()
#抽签程序
import random
result=input("请输入名单(每个名字用逗号隔开)：")
result_list=result.split(",")
if len(result_list)<1:
    print("名单不能为空，请重新输入")
else:
    fn=min(3,len(result_list))
    num=random.randint(1,fn)
    selt=random.sample(result_list,num)
    print(f"随机抽取的人数是{num}")
    for name in selt:
        print(name.strip())


