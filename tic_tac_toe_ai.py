import math
import random


# Display board
def print_board(board):
    print()
    for row in [board[i:i+3] for i in range(0,9,3)]:
        print("| " + " | ".join(row) + " |")
    print()


# Check winner
def check_winner(board):

    winning_positions = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]

    for a,b,c in winning_positions:

        if board[a] == board[b] == board[c] != " ":
            return board[a]

    if " " not in board:
        return "Tie"

    return None



# Minimax Algorithm
def minimax(board, depth, is_maximizing):

    result = check_winner(board)


    if result == "O":
        return 1

    if result == "X":
        return -1

    if result == "Tie":
        return 0



    if is_maximizing:

        best_score = -math.inf


        for i in range(9):

            if board[i] == " ":

                board[i] = "O"

                score = minimax(board, depth+1, False)

                board[i] = " "

                best_score = max(score,best_score)


        return best_score



    else:

        best_score = math.inf


        for i in range(9):

            if board[i] == " ":

                board[i]="X"

                score=minimax(board,depth+1,True)

                board[i]=" "

                best_score=min(score,best_score)


        return best_score




# AI move
def ai_move(board):

    best_score = -math.inf
    move = 0


    for i in range(9):

        if board[i]==" ":

            board[i]="O"

            score=minimax(board,0,False)

            board[i]=" "


            if score > best_score:

                best_score=score
                move=i


    board[move]="O"



# Game

board=[" "]*9


print("TIC TAC TOE AI")
print("You are X")
print("AI is O")


while True:

    print_board(board)


    # Human move

    position=int(input("Enter position (1-9): "))-1


    if board[position]!=" ":
        print("Invalid move")
        continue


    board[position]="X"



    if check_winner(board):
        break



    # AI move

    ai_move(board)

    print("\nAI played")



    if check_winner(board):
        break



print_board(board)


winner=check_winner(board)


if winner=="Tie":
    print("Game Draw")

elif winner=="X":
    print("You Win!")

else:
    print("AI Wins!")