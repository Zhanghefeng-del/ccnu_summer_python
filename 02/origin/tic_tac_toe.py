"""井字棋：两名玩家轮流落子，先把三个棋子连成一条线的一方获胜。

棋盘格子按小键盘的方式编号：
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9

难度：★★★★☆
练习点：二维列表、整除与取余把编号换算成行列、把大问题拆成小函数、循环与判断。
"""

EMPTY = " "


def new_board():
    board = []
    for _ in range(3):
        board.append([EMPTY, EMPTY, EMPTY])
    return board


def print_board(board):
    print()
    for row_index in range(3):
        row = board[row_index]
        print(f" {row[0]} | {row[1]} | {row[2]} ")
        if row_index < 2:
            print("---+---+---")
    print()


def find_winner(board):
    """把 8 条可能连成线的位置收集起来逐条检查，有人连成线就返回其棋子。"""
    lines = []
    for i in range(3):
        lines.append([board[i][0], board[i][1], board[i][2]])
        lines.append([board[0][i], board[1][i], board[2][i]])
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    for line in lines:
        if line[0] != EMPTY and line[0] == line[1] == line[2]:
            return line[0]
    return None


def is_full(board):
    for row in board:
        if EMPTY in row:
            return False
    return True


def main():
    board = new_board()
    player = "X"

    print("井字棋！两人轮流输入 1-9 落子，X 先手。")

    while True:
        print_board(board)
        choice = input(f"轮到 {player}，请输入格子编号(1-9)：").strip()

        if choice not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            print("请输入 1 到 9 之间的数字。")
            continue

        position = int(choice) - 1
        row = position // 3
        column = position % 3

        if board[row][column] != EMPTY:
            print("这个格子已经被占了，换一个。")
            continue

        board[row][column] = player

        winner = find_winner(board)
        if winner is not None:
            print_board(board)
            print(f"{winner} 连成一线，获胜！")
            break

        if is_full(board):
            print_board(board)
            print("棋盘满了，平局！")
            break

        player = "O" if player == "X" else "X"


if __name__ == "__main__":
    main()
