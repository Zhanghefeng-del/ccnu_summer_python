"""猜单词：电脑随机挑一个英文单词，你每次猜一个字母，猜错 6 次就输了。

难度：★★☆☆☆
练习点：列表与集合、字符串遍历、in 运算符、while 循环、continue 跳过本轮。
"""

import random

WORDS = ["python", "banana", "computer", "summer", "keyboard", "orange", "school"]
MAX_LIVES = 6


def make_display(word, guessed_letters):
    """把已猜中的字母显示出来，没猜中的用下划线代替。"""
    shown = ""
    for letter in word:
        if letter in guessed_letters:
            shown += letter + " "
        else:
            shown += "_ "
    return shown.strip()


def main():
    word = random.choice(WORDS)
    guessed_letters = set()
    lives = MAX_LIVES

    print(f"猜单词游戏！单词有 {len(word)} 个字母，你有 {MAX_LIVES} 次猜错的机会。")

    while lives > 0:
        print(f"\n{make_display(word, guessed_letters)}    剩余机会：{lives}")
        letter = input("猜一个字母：").strip().lower()

        if len(letter) != 1 or not letter.isalpha():
            print("请输入单个英文字母。")
            continue

        if letter in guessed_letters:
            print("这个字母已经猜过了，换一个吧。")
            continue

        guessed_letters.add(letter)

        if letter in word:
            print("猜中了！")
            if "_" not in make_display(word, guessed_letters):
                print(f"\n恭喜，你猜出了单词：{word}")
                return
        else:
            lives -= 1
            print("这个字母不在单词里。")

    print(f"\n机会用完了，正确答案是：{word}")


if __name__ == "__main__":
    main()
