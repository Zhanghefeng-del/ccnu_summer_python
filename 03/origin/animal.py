# 类入门小例子：继承
# 练习重点：父类 / 子类 / 继承 / super() / 方法重写(override)


class Animal:
    """动物：父类（基类）。"""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"我叫{self.name}，今年{self.age}岁。")

    def make_sound(self):
        """子类通常会重写这个方法。"""
        print("发出某种声音...")

    def eat(self):
        print(f"{self.name} 正在吃东西。")


class Dog(Animal):
    """狗：继承 Animal，自动拥有父类的属性和方法。"""

    def __init__(self, name, age, breed):
        # 调用父类 __init__，先初始化 name、age
        super().__init__(name, age)
        # 子类自己的新属性
        self.breed = breed
    # 对于子类和父类的同名函数 / 同名方法 用子类的 -->子可以重写父类的方法
    def make_sound(self):
        """重写父类方法：狗有自己的叫声。"""
        print(f"{self.name}：汪汪汪！")

    # 没有自己的eat
    
    def fetch(self):
        """子类独有的方法，父类没有。"""
        print(f"{self.name}（{self.breed}）去捡球了！")
    #没有climb


class Cat(Animal):
    """猫：同样继承 Animal。"""

    def make_sound(self):
        print(f"{self.name}：喵喵喵！")

    def climb(self):
        print(f"{self.name} 爬上了柜子。")


def main():
    # 1. 父类对象
    animal = Animal("小动物", 2)
    animal.introduce()
    animal.make_sound()
    animal.eat()

    print()

    # 2. 子类对象：能用父类方法，也能用自己的方法
    dog = Dog("旺财", 3, "柴犬")
    dog.introduce()  # 继承自 Animal
    dog.make_sound()  # 重写后的版本
    dog.eat()  # 继承自 Animal
    dog.fetch()  # Dog 独有

    print()

    cat = Cat("咪咪", 1)
    cat.introduce()
    cat.make_sound()
    cat.climb()

    print()

    # 3. 多态：同样调用 make_sound，不同对象表现不同
    pets = [Dog("豆豆", 2, "柯基"), Cat("橘子", 4), Animal("未知", 1)]
    for pet in pets:
        pet.make_sound()


if __name__ == "__main__":
    main()

#设计思想
# 提炼出 base class  --- 基类 / 父类  <----基础共性特征 抽象成class