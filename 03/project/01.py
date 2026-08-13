# class Student:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score


# s1 = Student("小明", 90)
# s2 = Student("小红", 85)

# print(s1.name)   # 小明
# print(s1.score)  # 90
# print(s2.name)   # 小红

#声明类型的方法  class <类名>
class Student:
    # 类属性  --- 所有实例共享的属性
    # school = "清华大学"
    # 学生  姓名 年龄 学号
    # self 指代的是 实例本身
    def __init__(self, inputName:str, inputAge:int, inputStudent_id:str, inputSchool:str = "清华大学"):
        self.name = inputName
        self.age = inputAge
        self.student_id = inputStudent_id
        self.school = inputSchool
    
    # def xxxx: 都叫做 class <名>的 "方法"
    def addAge(self, inputAge:int):
        self.age += inputAge

        
        

if __name__ == "__main__":
    
    Student()
    # 实例化 ====  用class的模版创造一个 "真实的" 对象  ---- 叫做实例
    s1 = Student(self, "小明1", 18, "1234567890", "北京大学")
    s2 = Student("小明2", 18, "1234567890")
    # s1 和 s2 是两个不同的对象 所以不相等 他们的引用/地址 不一样
    print(s1 == s2)
    print(f"{s1.name} 的学校是 {s1.school}")
    print(f"{s2.name} 的学校是 {s2.school}")
    print(s1.name)
    print(s1.age)
    print(s1.student_id)
    
