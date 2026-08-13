import random 

def random_toss():
    return random.choice(["head", "tail"])

def main():
    while True:
        flag = False
        
        answer = input("please choose the coin side head or tail : ").strip().lower()
        
        if answer not in ["head", "tail"]:
            print("invalid input, please try again")
            continue
        
        random_res = random_toss()
        
        print(f"you got {random_res}")
        
        if random_res == answer:
            print("you win")
        else:
            print("you lose")
        while True:
            play_again = input("do you want to play again? (y/n) ").strip().lower()
            if play_again in ["y", "yes"]:
                flag = False # 0 不退出
                break
            if play_again in ["n", "no"]:
                flag = True # 1 退出
                break
        if flag:
            break
            
if __name__ == "__main__":
    main()