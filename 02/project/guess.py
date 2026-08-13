import random

max_times = 3



def guess_number():
    
    guess  = 0

    while True:
        cnt = 0
        number = random.randint(1, 100)
        while guess != number:
            cnt += 1 # cnt = cnt + 1   xxxx = 2 + 1   cnt -= 1
            guess = int(input("请输入你猜的数字: "))
            # 先给出本次猜测的反馈，再判断是否结束
            if guess == number:
                print("恭喜，你猜对了！")
                break ## 猜对就结束
            elif guess < number:
                print("猜的数字小了...")
            elif guess > number:
                print("猜的数字大了...")

            if cnt >= max_times:
                print(f"你已经猜了{max_times}次了，游戏结束。正确答案是 {number}")
                break ## 次数用尽，跳出循环
        
        res = input("是否继续游戏？(y/n): ")
        if res == "n":
            break
        elif res == "y":
            continue
        else:
            print("输入错误，请输入y或n")
            continue
        flag = 0
    print("循环结束")    

if __name__ == "__main__":
    guess_number()