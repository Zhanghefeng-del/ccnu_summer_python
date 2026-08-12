# 类入门小例子：学生成绩管理
# 练习重点：class / __init__ / self / 实例属性 / 实例方法


class Student:
    """表示一个学生。"""

    def __init__(self, name, age):
        """
        创建学生对象时自动调用。
        self 指「当前这个对象自己」。
        """
        self.name = name  # 实例属性：姓名
        self.age = age  # 实例属性：年龄
        self.scores = []  # 实例属性：成绩列表，初始为空

    def introduce(self):
        """自我介绍。"""
        print(f"大家好，我叫{self.name}，今年{self.age}岁。")

    def add_score(self, Addscore):
        """添加一门成绩（0~100）。"""
        if 0 <= Addscore <= 100:
            self.scores.append(Addscore)
            print(f"{self.name} 新增成绩：{Addscore}")
        else:
            print("成绩必须在 0~100 之间")

    def average(self):
        """计算平均分；没有成绩时返回 0。"""
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)

    def is_pass(self):
        """平均分 >= 60 算及格。"""
        return self.average() >= 60

    def show_report(self):
        """打印成绩单。"""
        avg = self.average()
        status = "及格" if self.is_pass() else "不及格"
        print(f"--- {self.name} 的成绩单 ---")
        print(f"成绩：{self.scores}")
        print(f"平均分：{avg:.1f}（{status}）")


def main():
    # 1. 用类创建对象（实例化）
    s1 = Student("小明", 18)
    s2 = Student("小红", 19)

    # 2. 调用对象的方法
    s1.introduce()
    s1.add_score(88)
    s1.add_score(92)
    s1.add_score(75)
    s1.show_report()

    print()

    s2.introduce()
    s2.add_score(55)
    s2.add_score(60)
    s2.show_report()

    # 3. 也可以直接读写属性
    print()
    print(f"{s1.name} 一共有 {len(s1.scores)} 门成绩")


if __name__ == "__main__":
    main()
