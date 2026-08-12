def printHello():
    pass
    
    
def add(a:int, b:int) -> int:
    return a + b

if __name__ == "__main__":
    a = 5
    b = int(input("请输入一个数字: "))
    if a > b:
        pass # 在不报错的情况下不管
            # 冷暴力 占位符  表示 我还没想好写什么 先占个位置 不报错
    else:
        print("a <= b")