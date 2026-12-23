"""The rules of ultimate tic-tac-toe, with no input or printing."""

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]
DRAW = "draw"


class Board:
    """A 3x3 board. The big board uses it too, with the results of the small boards as its marks."""

    def __init__(self):
        self.cells = [None] * 9

    @property
    def result(self):
        """"X" or "O" for a win, DRAW when no empty cell is left, otherwise None."""
        for a, b, c in LINES:
            if self.cells[a] in ("X", "O") and self.cells[a] == self.cells[b] == self.cells[c]:
                return self.cells[a]
        return None if None in self.cells else DRAW


class Game:
    def __init__(self):
        self.boards = [Board() for _ in range(9)]
        self.big = Board()
        self.player = "X"
        self.forced = None  # the board that must be played next, or None for any open board

    @property
    def result(self):
        return self.big.result

    def open_boards(self):
        if self.result:
            return []
        if self.forced is not None:
            return [self.forced]
        return [i for i, r in enumerate(self.big.cells) if r is None]

    def moves(self):
        return [(b, c) for b in self.open_boards()
                for c, mark in enumerate(self.boards[b].cells) if mark is None]

    def play(self, board, cell):
        if (board, cell) not in self.moves():
            raise ValueError("that move is not allowed")
        self.boards[board].cells[cell] = self.player
        self.big.cells[board] = self.boards[board].result
        # The cell just played picks the next board, unless that board is finished.
        self.forced = cell if self.big.cells[cell] is None else None
        self.player = "O" if self.player == "X" else "X"
