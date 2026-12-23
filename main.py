"""Play in the terminal: python main.py"""
from game import DRAW, Game


def draw(game):
    """The 81 cells as text. A finished small board is filled with its winner's mark."""
    def cell(board, i):
        result = game.big.cells[board]
        if result in ("X", "O"):
            return result
        return game.boards[board].cells[i] or ("." if board in game.open_boards() else " ")

    lines = []
    for big_row in range(3):
        for row in range(3):
            lines.append(" ║ ".join(
                " │ ".join(cell(big_row * 3 + b, row * 3 + c) for c in range(3)) for b in range(3)))
            if row < 2:
                lines.append("─║─".join(["─┼─".join("───")] * 3))
        if big_row < 2:
            lines.append("═╬═".join(["═" * 9] * 3))
    return "\n".join(lines)


def ask(prompt, allowed):
    while True:
        answer = input(prompt).strip()
        if answer.lower() in ("q", "quit"):
            raise SystemExit("Bye!")
        if answer.isdigit() and int(answer) - 1 in allowed:
            return int(answer) - 1
        print("  Choose one of:", ", ".join(str(n + 1) for n in allowed))


def main():
    game = Game()
    print("Ultimate tic-tac-toe. Boards and cells are numbered 1 to 9, left to right, top to bottom.")
    print("Your cell decides which board the other player must use. Type q to quit.")
    while not game.result:
        print(f"\n{draw(game)}\n")
        boards = game.open_boards()
        if len(boards) == 1:
            board = boards[0]
            print(f"{game.player} plays in board {board + 1}.")
        else:
            board = ask(f"{game.player}, choose a board: ", boards)
        cell = ask(f"{game.player}, choose a cell: ", [c for b, c in game.moves() if b == board])
        game.play(board, cell)
    print(f"\n{draw(game)}\n")
    print("It's a draw." if game.result == DRAW else f"{game.result} wins!")


if __name__ == "__main__":
    main()
