import random

win = 0
lose = 0
draw = 0

# 数字 -> 文字映射
choice_map = {0: "石头", 1: "剪刀", 2: "布"}
# 获胜条件：玩家key 能击败 value
win_rule = {0: 1, 1: 2, 2: 0}

while True: 
    print("\n请选择：0石头，1剪刀，2布")
    guess = int(input("请输入0/1/2："))
    computer = random.randint(0, 2)

    my_choice = choice_map[guess]
    com_choice = choice_map[computer]

    print(f"你出的是：{my_choice}")
    print(f"电脑出的是：{com_choice}")

    # 判断胜负
    if guess == computer:
        print("平局！")
        draw += 1
    elif win_rule[guess] == computer:
        print("恭喜，你赢了！")
        win += 1
    else:
        print("很遗憾，你输了！")
        lose += 1

    print(f"当前战绩：赢 {win}，输 {lose}，平 {draw}")
    is_continue = int(input("继续玩吗？1继续，0退出："))
    if is_continue == 0:
        print("游戏结束！")
        break
