# Ultimate tic-tac-toe

[![tests](https://github.com/iamsudaiskhan/ultimate-tic-tac-toe/actions/workflows/tests.yml/badge.svg)](https://github.com/iamsudaiskhan/ultimate-tic-tac-toe/actions/workflows/tests.yml)

Tic-tac-toe on nine boards at once, for two players in the terminal. Pure Python, no dependencies.

```bash
python main.py
```

## Rules

- Win a small board to claim that square on the big board. Three squares in a row win the game.
- **Your cell picks the next board.** If you play in the top right cell, the other player must play in the top right board.
- If that board is already finished, they can play in any open board.

Dots show where you can play. A board that has been won fills up with the winner's mark. Here O has won the top right board, and the next move must go in the top left one:

```
O │ . │ X ║   │   │   ║ O │ O │ O
──┼───┼───║───┼───┼───║───┼───┼──
X │ . │ X ║   │   │   ║ O │ O │ O
──┼───┼───║───┼───┼───║───┼───┼──
. │ . │ . ║   │   │   ║ O │ O │ O
```

## Code

- `game.py` has the rules in two classes, `Board` and `Game`. The big board is also a `Board`, with the small results as its marks.
- `main.py` handles the drawing and the typing.

## Tests

```bash
pip install pytest
pytest
```

The tests check every winning line for both players, the rule for choosing boards, and 300 random games from start to finish.
