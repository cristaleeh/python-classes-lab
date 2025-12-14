class Game:
    def __init__(self):
        self.turn = "X"
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }

    # --------------------------
    # RENDERING
    # --------------------------
    def print_board(self):
        b = self.board
        print(f"""
            A   B   C
        1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
            ----------
        2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
            ----------
        3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    # --------------------------
    # PLAYER INPUT
    # --------------------------
    def get_move(self):
        while True:
            move = input("Enter a valid move (example: A1): ").lower()

            if move not in self.board:
                print("Invalid input! Enter something like A1, B2, C3.")
                continue

            if self.board[move] is not None:
                print("That spot is already taken! Try again.")
                continue

            self.board[move] = self.turn
            break

    # --------------------------
    # WIN CHECK
    # --------------------------
    def check_for_winner(self):
        b = self.board
        wins = [
            ['a1', 'b1', 'c1'],  # row 1
            ['a2', 'b2', 'c2'],  # row 2
            ['a3', 'b3', 'c3'],  # row 3
            ['a1', 'a2', 'a3'],  # col a
            ['b1', 'b2', 'b3'],  # col b
            ['c1', 'c2', 'c3'],  # col c
            ['a1', 'b2', 'c3'],  # diag 1
            ['a3', 'b2', 'c1']   # diag 2
        ]

        for combo in wins:
            if b[combo[0]] and (b[combo[0]] == b[combo[1]] == b[combo[2]]):
                self.winner = self.turn
                return

    # --------------------------
    # TIE CHECK
    # --------------------------
    def check_for_tie(self):
        if not self.winner and all(value is not None for value in self.board.values()):
            self.tie = True

    # --------------------------
    # SWITCHING TURNS
    # --------------------------
    def switch_turn(self):
        self.turn = "O" if self.turn == "X" else "X"

    # --------------------------
    # MAIN GAME LOOP
    # --------------------------
    def play_game(self):
        print("Welcome to Tic-Tac-Toe!")

        while not self.winner and not self.tie:
            self.render()
            self.get_move()
            self.check_for_winner()
            self.check_for_tie()
            if not self.winner and not self.tie:
                self.switch_turn()

        # Game over
        self.render()


# ------------------------------
# RUN THE GAME
# ------------------------------
if __name__ == "__main__":
    game = Game()
    game.play_game()
