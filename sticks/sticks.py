from random import randint, choice, random
import pandas as pd


def print_board(board):
    for row in board:
        print(f"{row[0] if row[0] < 5 else 0} {row[1] if row[1] < 5 else 0}")


class Sticks:
    max_depth = 5
    difficulty = 1

    def __init__(self):
        self.board = [[1, 1], [1, 1]]
        self.me = 0
        self.opp = 1

    def set_piece(self, piece):
        self.me = piece
        self.opp = (1 + piece) % 2

    def print(self):
        for row in self.board:
            print(f"{row[0] if row[0] < 5 else 0} {row[1] if row[1] < 5 else 0}")

    def opponent_move(self, move):

        if move[0] == "S":
            value = min(self.board[self.opp][0], self.board[self.opp][1])
            self.board[self.opp][0] = value // 2
            self.board[self.opp][1] = value // 2
            return

        if move[0] == "L":
            value = self.board[self.opp][0]
        else:
            value = self.board[self.opp][1]

        if move[1] == "L":
            self.board[self.me][0] = min(self.board[self.me][0] + value, 5)
        else:
            self.board[self.me][1] = min(self.board[self.me][1] + value, 5)

    def succ(self, state, piece):

        if state[piece][1] >= 5:
            return_list = []
            if state[(piece + 1) % 2][0] < 5:
                return_list.append("LL")
            if state[(piece + 1) % 2][1] < 5:
                return_list.append("LR")
            if state[piece][0] % 2 == 0:
                return_list.append("S")
            return return_list

        if state[piece][0] >= 5:
            return_list = []
            if state[(piece + 1) % 2][0] < 5:
                return_list.append("RL")
            if state[(piece + 1) % 2][1] < 5:
                return_list.append("RR")
            if state[piece][1] % 2 == 0:
                return_list.append("S")
            return return_list

        return_list = []
        if state[(piece + 1) % 2][0] < 5:
            return_list.append("LL")
            return_list.append("RL")
        if state[(piece + 1) % 2][1] < 5:
            return_list.append("RR")
            return_list.append("LR")

        return return_list

    def heuristic(self, state):
        winner = self.has_winner(state)

        if winner != 0:
            return winner

        # return (state[self.opp][0] + state[self.opp][1] - state[self.me][0] - state[self.me][1]) / 10
        return 0

    def has_winner(self, state):

        if state[self.me][0] == state[self.me][1] == 5:
            return -1
        if state[self.opp][0] == state[self.opp][1] == 5:
            return 1
        return 0

    def max_value(self, state, depth):
        if depth == self.max_depth or self.has_winner(state) != 0:
            return self.heuristic(state)
        value = -1
        for move in self.succ(state, self.me):
            if value == 1:
                return 1
            if move[0] == "S":

                l = state[self.me][0]
                r = state[self.me][1]

                split = (l + r - 5) // 2

                state[self.me][0] = split
                state[self.me][1] = split
                value = max(value, self.min_value(state, depth + 1))
                state[self.me][0] = l
                state[self.me][1] = r
            elif move == "LL":
                init = state[self.opp][0]
                state[self.opp][0] = min(state[self.opp][0] + state[self.me][0], 5)
                value = max(value, self.min_value(state, depth + 1))
                state[self.opp][0] = init
            elif move == "LR":
                init = state[self.opp][1]
                state[self.opp][1] = min(state[self.opp][1] + state[self.me][0], 5)
                value = max(value, self.min_value(state, depth + 1))
                state[self.opp][1] = init
            elif move == "RL":
                init = state[self.opp][0]
                state[self.opp][0] = min(state[self.opp][0] + state[self.me][1], 5)
                value = max(value, self.min_value(state, depth + 1))
                state[self.opp][0] = init
            elif move == "RR":
                init = state[self.opp][1]
                state[self.opp][1] = min(state[self.opp][1] + state[self.me][1], 5)
                value = max(value, self.min_value(state, depth + 1))
                state[self.opp][1] = init
        return value

    def min_value(self, state, depth):
        if depth == self.max_depth or self.has_winner(state) != 0:
            return self.heuristic(state)
        value = 1
        for move in self.succ(state, self.opp):
            if value == -1:
                return value
            if move[0] == "S":

                l = state[self.opp][0]
                r = state[self.opp][1]

                state[self.opp][0] = (l + r - 5) / 2
                state[self.opp][1] = (l + r - 5) / 2
                value = min(value, self.max_value(state, depth))
                state[self.opp][0] = l
                state[self.opp][1] = r
            elif move == "LL":
                init = state[self.me][0]
                state[self.me][0] = min(state[self.me][0] + state[self.opp][0], 5)
                value = min(value, self.max_value(state, depth))
                state[self.me][0] = init
            elif move == "LR":
                init = state[self.me][1]
                state[self.me][1] = min(state[self.me][1] + state[self.opp][0], 5)
                value = min(value, self.max_value(state, depth))
                state[self.me][1] = init
            elif move == "RL":
                init = state[self.me][0]
                state[self.me][0] = min(state[self.me][0] + state[self.opp][1], 5)
                value = min(value, self.max_value(state, depth))
                state[self.me][0] = init
            elif move == "RR":
                init = state[self.me][1]
                state[self.me][1] = min(state[self.me][1] + state[self.opp][1], 5)
                value = min(value, self.max_value(state, depth))
                state[self.me][1] = init
        return value

    def make_move(self, state, printing=False):
        value = -1
        loc = []

        moves = self.succ(state, self.me)
        if random() > self.difficulty:
            return choice(moves), 0.0

        for move in moves:

            if move == "LL":
                init = state[self.opp][0]
                state[self.opp][0] = min(state[self.opp][0] + state[self.me][0], 5)
                val = self.min_value(state, 0)
                state[self.opp][0] = init

                if printing:
                    print(f"Value of {move} is: {val}")

                if val == 1:
                    return move, val
                if not loc or val > value:
                    value = val
                    loc = [move]
                elif val == value:
                    loc.append(move)

            elif move == "LR":
                init = state[self.opp][1]
                state[self.opp][1] = min(state[self.opp][1] + state[self.me][0], 5)
                val = self.min_value(state, 0)
                state[self.opp][1] = init

                if printing:
                    print(f"Value of {move} is: {val}")

                if val == 1:
                    return move, val
                if not loc or val > value:
                    value = val
                    loc = [move]
                elif val == value:
                    loc.append(move)

            elif move == "RL":
                init = state[self.opp][0]
                state[self.opp][0] = min(state[self.opp][0] + state[self.me][1], 5)
                val = self.min_value(state, 0)
                state[self.opp][0] = init

                if printing:
                    print(f"Value of {move} is: {val}")

                if val == 1:
                    return move, val
                if not loc or val > value:
                    value = val
                    loc = [move]
                elif val == value:
                    loc.append(move)

            elif move == "RR":
                init = state[self.opp][1]
                state[self.opp][1] = min(state[self.opp][1] + state[self.me][1], 5)
                val = self.min_value(state, 0)
                state[self.opp][1] = init

                if printing:
                    print(f"Value of {move} is: {val}")

                if val == 1:
                    return move, val
                if not loc or val > value:
                    value = val
                    loc = [move]
                elif val == value:
                    loc.append(move)
            elif move == "S":

                l = state[self.me][0]
                r = state[self.me][1]

                state[self.me][0] = (l + r - 5) // 2
                state[self.me][1] = (l + r - 5) // 2
                val = self.min_value(state, 0)
                state[self.me][0] = l
                state[self.me][1] = r

                if printing:
                    print(f"Value of {move} is: {val}")

                if val == 1:
                    return move, val
                if not loc or val > value:
                    value = val
                    loc = [move]
                elif val == value:
                    loc.append(move)

        return choice(loc), value


def bot_battle(printing=True, depth1=5, depth2=5, diff1=1.0, diff2=1.0):  # computer is the top or 0

    game = Sticks()
    turn = randint(0, 1)

    ai_1 = Sticks()
    ai_2 = Sticks()
    ai_2.max_depth = depth2
    ai_1.max_depth = depth1
    ai_2.difficulty = depth2
    ai_1.difficulty = depth1

    ai_1.set_piece(0)
    ai_2.set_piece(1)

    board = [[1, 1], [1, 1]]

    while game.has_winner(board) == 0:
        if printing:
            for row in board:
                print(row)
        if turn == 1:
            move, _ = ai_1.make_move(board)
            if printing:
                print(f"Player 1's move: {move}")

            if move[0] == "S":
                l = board[0][0]
                r = board[0][1]

                val = (l + r - 5) // 2

                board[0][0] = val
                board[0][1] = val
            elif move == "LL":
                board[1][0] = min(board[1][0] + board[0][0], 5)
            elif move == "LR":
                board[1][1] = min(board[1][1] + board[0][0], 5)
            elif move == "RL":
                board[1][0] = min(board[1][0] + board[0][1], 5)
            elif move == "RR":
                board[1][1] = min(board[1][1] + board[0][1], 5)

        else:
            #game.print()
            move, _ = ai_2.make_move(board)
            if printing:
                print(f"Player 2's Move: {move}")

            if move[0] == "S":

                l = board[1][0]
                r = board[1][1]

                val = (l + r - 5) // 2

                board[1][0] = val
                board[1][1] = val

            elif move == "LL":
                board[0][0] = min(board[0][0] + board[1][0], 5)
            elif move == "LR":
                board[0][1] = min(board[0][1] + board[1][0], 5)
            elif move == "RL":
                board[0][0] = min(board[0][0] + board[1][1], 5)
            elif move == "RR":
                board[0][1] = min(board[0][1] + board[1][1], 5)

        turn = (turn + 1) % 2

    if printing:
        print_board(board)
        print(f"Winner: {turn + 1}")

    return turn + 1


def play_bot(difficulty=1.0):
    ai = Sticks()
    ai.difficulty = difficulty

    board = [[1, 1], [1, 1]]
    turn = randint(0, 1)
    ai.set_piece(0)

    while ai.has_winner(board) == 0:
        print_board(board)
        print()
        if turn == 1:
            print("Player's move: ")
            move = input()

            if move[0] == "S":
                l = board[1][0]
                r = board[1][1]

                val = (l + r - 5) // 2

                board[1][0] = val
                board[1][1] = val
            elif move == "LL":
                board[0][0] = min(board[0][0] + board[1][0], 5)
            elif move == "LR":
                board[0][1] = min(board[0][1] + board[1][0], 5)
            elif move == "RL":
                board[0][0] = min(board[0][0] + board[1][1], 5)
            elif move == "RR":
                board[0][1] = min(board[0][1] + board[1][1], 5)
        else:
            print()
            print("AI's move: ")
            move, _ = ai.make_move(board)
            print(move)

            if move[0] == "S":
                l = board[0][0]
                r = board[0][1]

                val = (l + r - 5) // 2

                board[0][0] = val
                board[0][1] = val
            elif move == "LL":
                board[1][0] = min(board[1][0] + board[0][0], 5)
            elif move == "LR":
                board[1][1] = min(board[1][1] + board[0][0], 5)
            elif move == "RL":
                board[1][0] = min(board[1][0] + board[0][1], 5)
            elif move == "RR":
                board[1][1] = min(board[1][1] + board[0][1], 5)

        turn = (turn + 1) % 2


def solve_csv():
    ai = Sticks()
    ai.max_depth = 7

    header = ["MS"]

    for k in range(5):
        for m in range(k, 5):
            header.append(f"{k + 1}{m + 1}")

    with open("moves.csv", "w") as f:
        f.write(",".join(header))
        f.write("\n")

    for i in range(5):
        for j in range(i, 5):
            row = [f'{i + 1}{j + 1}']
            for k in range(5):
                for m in range(k, 5):
                    if k == m == 4:
                        continue
                    move, value = ai.make_move([[i + 1, j + 1], [k + 1, m + 1]])
                    row.append(str(move))

            output = ",".join(row)
            with open("moves.csv", "a") as f:
                f.write(output)
                f.write("\n")
            print(output)


def play_csv():
    board = [[1, 1], [1, 1]]

    turn = randint(0, 1)
    ai = Sticks()

    df = pd.read_csv("moves.csv")

    while ai.has_winner(board) == 0:
        print_board(board)
        print()
        if turn == 0:
            print("Player's move: ")
            move = input()

            if move[0] == "S":
                l = board[1][0]
                r = board[1][1]

                val = (l + r - 5) // 2

                board[1][0] = val
                board[1][1] = val
            elif move == "LL":
                board[0][0] = min(board[0][0] + board[1][0], 5)
            elif move == "LR":
                board[0][1] = min(board[0][1] + board[1][0], 5)
            elif move == "RL":
                board[0][0] = min(board[0][0] + board[1][1], 5)
            elif move == "RR":
                board[0][1] = min(board[0][1] + board[1][1], 5)

        else:
            bot = int(f"{min(board[0])}{max(board[0])}")
            player = f"{min(board[1])}{max(board[1])}"

            move = df.loc[df["MS"] == bot, player].iloc[0]
            if move == "S":
                val = min(board[0]) // 2
                board[0] = [val, val]
            elif move == "LL":
                if board[1][0] <= board[1][1]:
                    board[1][0] = min(board[1][0] + min(board[0]), 5)
                else:
                    board[1][1] = min(board[1][1] + min(board[0]), 5)
            elif move == "LR":
                if board[1][0] > board[1][1]:
                    board[1][0] = min(board[1][0] + min(board[0]), 5)
                else:
                    board[1][1] = min(board[1][1] + min(board[0]), 5)
            elif move == "RR":
                if board[1][0] > board[1][1]:
                    board[1][0] = min(board[1][0] + max(board[0]), 5)
                else:
                    board[1][1] = min(board[1][1] + max(board[0]), 5)
            elif move == "RL":
                if board[1][0] <= board[1][1]:
                    board[1][0] = min(board[1][0] + max(board[0]), 5)
                else:
                    board[1][1] = min(board[1][1] + max(board[0]), 5)

        turn = (turn + 1) % 2


if __name__ == "__main__":

    play_bot()
