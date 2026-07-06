import random

WINNING_LINES = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def print_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def is_winner(board, marker):
    return any(all(board[pos] == marker for pos in line) for line in WINNING_LINES)


def is_draw(board):
    return all(cell != " " for cell in board)


def choose_mode():
    while True:
        print("Choose game mode:")
        print("1) Two players")
        print("2) Play against computer")
        choice = input("Enter 1 or 2: ").strip()
        if choice in {"1", "2"}:
            return int(choice)
        print("Invalid choice. Please enter 1 or 2.")


def choose_player_marker():
    while True:
        marker = input("Player 1, choose your marker (X or O): ").strip().upper()
        if marker in {"X", "O"}:
            return marker, "O" if marker == "X" else "X"
        print("Please choose X or O.")


def get_move(board, player_name):
    while True:
        move = input(f"{player_name}, enter your move (1-9): ").strip()
        if not move.isdigit():
            print("Please enter a number between 1 and 9.")
            continue
        index = int(move) - 1
        if index < 0 or index > 8:
            print("Choose a position from 1 to 9.")
            continue
        if board[index] != " ":
            print("That cell is already taken. Choose another one.")
            continue
        return index


def computer_move(board, marker, opponent_marker):
    # win if possible
    for i in range(9):
        if board[i] == " ":
            board[i] = marker
            if is_winner(board, marker):
                board[i] = " "
                return i
            board[i] = " "

    # block opponent
    for i in range(9):
        if board[i] == " ":
            board[i] = opponent_marker
            if is_winner(board, opponent_marker):
                board[i] = " "
                return i
            board[i] = " "

    # center if available
    if board[4] == " ":
        return 4

    # opposite corner if available
    for move in [0, 2, 6, 8]:
        if board[move] == " ":
            return move

    # random available cell
    empties = [i for i, value in enumerate(board) if value == " "]
    return random.choice(empties)


def play_game():
    board = [" "] * 9
    mode = choose_mode()
    player1_marker, player2_marker = choose_player_marker()
    current_marker = player1_marker
    player_names = ["Player 1", "Player 2"]

    if mode == 2:
        player_names[1] = "Computer"
        print(f"Computer will play as {player2_marker}.")

    print_board([str(i + 1) for i in range(9)])
    print("Board positions are shown above for your reference.")

    while True:
        print_board(board)

        if mode == 2 and current_marker == player2_marker:
            move = computer_move(board, player2_marker, player1_marker)
            print(f"Computer chooses position {move + 1}.")
        else:
            player_index = 0 if current_marker == player1_marker else 1
            move = get_move(board, player_names[player_index])

        board[move] = current_marker

        if is_winner(board, current_marker):
            print_board(board)
            winner = "Player 1" if current_marker == player1_marker else player_names[1]
            print(f"{winner} wins with {current_marker}!")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        current_marker = player2_marker if current_marker == player1_marker else player1_marker

    print("Thanks for playing!")


def main():
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
