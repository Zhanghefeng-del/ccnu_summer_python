"""凯撒密码：把每个英文字母按固定位数平移，实现加密和解密。

例如位移 3 时，a 变成 d，z 绕回来变成 c；非字母字符（空格、数字、标点）原样保留。

难度：★★★☆☆
练习点：字符串遍历、ord / chr 与字符编码、取余实现循环、函数复用、菜单循环。
"""

ALPHABET_SIZE = 26


def caesar(text, shift, mode):
    """mode 为 encode 时加密，为 decode 时解密（反方向平移）。"""
    if mode == "decode":
        shift = -shift

    result = ""
    for char in text:
        if char.isalpha():
            # 大小写的起点不同，分别以 A 或 a 作为基准
            base = ord("A") if char.isupper() else ord("a")
            offset = (ord(char) - base + shift) % ALPHABET_SIZE
            result += chr(base + offset)
        else:
            result += char
    return result


def ask_int(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("请输入一个整数。")


def main():
    print("凯撒密码小工具")

    while True:
        mode = input("\n输入 encode 加密，decode 解密，quit 退出：").strip().lower()

        if mode == "quit":
            print("再见！")
            break

        if mode not in ["encode", "decode"]:
            print("只能输入 encode、decode 或 quit。")
            continue

        text = input("请输入内容：")
        shift = ask_int("请输入位移数字：") % ALPHABET_SIZE

        print(f"结果：{caesar(text, shift, mode)}")


if __name__ == "__main__":
    main()
