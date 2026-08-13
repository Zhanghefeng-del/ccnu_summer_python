"""知识问答：依次出题，玩家输入选项编号作答，最后统计得分。

难度：★★☆☆☆
练习点：列表套字典的数据结构、enumerate 遍历、输入校验、按分数分档评价。
"""

QUESTIONS = [
    {
        "question": "Python 中用来在屏幕上输出内容的函数是？",
        "options": ["input", "print", "return", "len"],
        "answer": 2,
    },
    {
        "question": "下面哪个符号用来写单行注释？",
        "options": ["//", "/* */", "#", "--"],
        "answer": 3,
    },
    {
        "question": "len(\"hello\") 的结果是？",
        "options": ["4", "5", "6", "报错"],
        "answer": 2,
    },
    {
        "question": "哪种数据类型可以用花括号 {} 创建，并按键取值？",
        "options": ["列表 list", "元组 tuple", "字典 dict", "字符串 str"],
        "answer": 3,
    },
    {
        "question": "循环中用来提前结束整个循环的关键字是？",
        "options": ["break", "continue", "pass", "return"],
        "answer": 1,
    },
]


def ask_one(index, item):
    """出一道题，答对返回 True。"""
    print(f"\n第 {index} 题：{item['question']}")
    for option_number, option_text in enumerate(item["options"], start=1):
        print(f"  {option_number}. {option_text}")

    while True:
        choice = input("请输入选项编号：").strip()
        if choice in ["1", "2", "3", "4"]:
            break
        print("请输入 1 到 4 之间的编号。")

    correct_text = item["options"][item["answer"] - 1]
    if int(choice) == item["answer"]:
        print("回答正确！")
        return True

    print(f"回答错误，正确答案是 {item['answer']}. {correct_text}")
    return False


def main():
    score = 0

    print(f"知识问答开始，一共 {len(QUESTIONS)} 道题。")

    for index, item in enumerate(QUESTIONS, start=1):
        if ask_one(index, item):
            score += 1

    print(f"\n答题结束，你的得分是 {score}/{len(QUESTIONS)}。")
    if score == len(QUESTIONS):
        print("满分，基础很扎实！")
    elif score >= len(QUESTIONS) / 2:
        print("及格了，再复习一下错题。")
    else:
        print("再把课件过一遍吧。")


if __name__ == "__main__":
    main()
