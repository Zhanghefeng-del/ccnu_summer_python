#!/usr/bin/python3
 
# age = int(input("请输入你家狗狗的年龄: "))
# print("")
# if age <= 0:
#     print("你是在逗我吧!")
# elif age == 1:
#     print("相当于 14 岁的人。")
# elif age == 2:
#     print("相当于 22 岁的人。")
# elif age > 2:
#     human = 22 + (age -2)*5
#     print("对应人类年龄: ", human)
    
# switch case   --- dict + if elif 
 
### 退出提示
# input("点击 enter 键退出")


list_1 = [1,2,3,4,5]
int_num = 10 # 不可遍历的

str_1 = "hello world" # 可遍历的

# for num in list_1: # list_1 一定是可以遍历的 可迭代的对象
#     print(num)


# range
# range(start, end, step)
# [strat, end) [strat, end - 1]s
for i in range(1, 10, 1):
    print(i)