"""口算挑战：随机出 10 道加减乘法题，答对得分，最后统计成绩和用时。

难度：★★☆☆☆
练习点：random、time 计时、for 循环、try / except 处理非法输入、函数返回多个值。
"""

import random
import time

TOTAL_QUESTIONS = 10


def make_question():
    """随机生成一道题，返回题面和正确答案。"""
    a = random.randint(1, 20)
    b = random.randint(1, 20)
    operator = random.choice(["+", "-", "*"])

    if operator == "+":
        answer = a + b
    elif operator == "-":
        answer = a - b
    else:
        answer = a * b

    return f"{a} {operator} {b}", answer


def ask_int(prompt):
    """一直追问，直到用户输入一个整数为止。"""
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("请输入一个整数，例如 42。")


def main():
    score = 0

    print(f"口算挑战开始，一共 {TOTAL_QUESTIONS} 道题，计时开始！")
    start_time = time.time()

    for index in range(1, TOTAL_QUESTIONS + 1):
        question, answer = make_question()
        user_answer = ask_int(f"第 {index} 题：{question} = ")

        if user_answer == answer:
            score += 1
            print("答对了！")
        else:
            print(f"答错了，正确答案是 {answer}。")

    used_seconds = time.time() - start_time

    print(f"\n你答对 {score}/{TOTAL_QUESTIONS} 题，用时 {used_seconds:.1f} 秒。")
    if score == TOTAL_QUESTIONS:
        print("全对，太厉害了！")
    elif score >= TOTAL_QUESTIONS / 2:
        print("还不错，继续练习。")
    else:
        print("多练几遍就熟了。")


if __name__ == "__main__":
    main()
