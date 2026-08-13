import random

choice_map = { "0": "石头", "1": "剪刀", "2": "布"}

# 功能一样的代码块  -----》 提炼成函数
def get_choice(number :int) -> str :
    if number not in [0, 1, 2]:
        return "无效的输入"
    
    if number == 0:
        return "石头"
    elif number == 1:
        return "剪刀"
    else: # 2 
        return "布"
    
def is_win(guess:int) -> int:
   if guess == 0:
    return 1
   elif guess == 1:
    return 2
   else:
    return 0

def main():
    win = 0
    lose = 0
    draw = 0

    # 用dict 做一个 映射  x --- > y  
    choice_map = { "0": "石头", "1": "剪刀", "2": "布"}
    win_rule = {0: 1, 1: 2, 2: 0}
    while True:
        print("\n请选择：0石头，1剪刀，2布")
        guess = int(input("请输入0/1/2："))
        computer = random.randint(0, 2)
            
        my_choice = choice_map[guess]
        computer_choice = choice_map[computer]
        

        print("你出的是：", my_choice)
        print("电脑出的是：", computer_choice)

        # 判断胜负
        if guess == computer:
            print("平局！")
            draw = draw + 1
            # 硬编码 ---- 可读性不高  --- 只有很了解这项目的人才能一下get到
            # 404 500 501 --》 str  404 --》 "找不到"
        # elif (guess == 0 and computer == 1) or (guess == 1 and computer == 2) or (guess == 2 and computer == 0):
        elif is_win(guess) == computer:
        # elif win_rule[guess] == computer:
        
            print("恭喜，你赢了！")
            win = win + 1
        else:
            print("很遗憾，你输了！")
            lose = lose + 1

        print("当前战绩：赢", win, "输", lose, "平", draw)
        is_continue = int(input("继续玩吗？1继续，0退出："))
        if is_continue == 0:
            print("游戏结束！")
            break

if __name__ == "__main__":
    main()