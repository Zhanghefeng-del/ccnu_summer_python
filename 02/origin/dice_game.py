"""掷骰子比大小：你和电脑各掷一个骰子，点数大的赢，先赢 3 局的一方胜出。

难度：★☆☆☆☆
练习点：random 模块、while 循环、if / elif / else、f-string 格式化输出。
"""

import random

WIN_ROUNDS = 3


def roll():
    return random.randint(1, 6)


def main():
    player_score = 0
    computer_score = 0

    print(f"掷骰子比大小！先赢 {WIN_ROUNDS} 局的一方获胜。")

    while player_score < WIN_ROUNDS and computer_score < WIN_ROUNDS:
        input("\n按回车掷骰子...")

        player = roll()
        computer = roll()
        print(f"你掷出 {player} 点，电脑掷出 {computer} 点")

        if player > computer:
            player_score += 1
            print("这局你赢了！")
        elif player < computer:
            computer_score += 1
            print("这局电脑赢了。")
        else:
            print("平局，本局不计分。")

        print(f"当前比分  你 {player_score} : {computer_score} 电脑")

    if player_score > computer_score:
        print("\n恭喜，你赢下了整场比赛！")
    else:
        print("\n电脑赢下了整场比赛，再接再厉。")


if __name__ == "__main__":
    main()
