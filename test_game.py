import random

import pytest

import main
from game import DRAW, LINES, Board, Game


@pytest.mark.parametrize("line", LINES)
@pytest.mark.parametrize("mark", ["X", "O"])
def test_every_line_wins(line, mark):
    board = Board()
    for i in line:
        assert board.result is None
        board.cells[i] = mark
    assert board.result == mark


def test_full_board_without_a_line_is_a_draw():
    board = Board()
    board.cells = list("XOXXOOOXX")
    assert board.result == DRAW


def test_drawn_boards_do_not_make_a_line():
    big = Board()
    big.cells = [DRAW, DRAW, DRAW] + [None] * 6
    assert big.result is None


def test_cell_decides_the_next_board():
    game = Game()
    game.play(0, 4)
    assert game.open_boards() == [4]
    with pytest.raises(ValueError):
        game.play(3, 0)


def test_free_choice_when_the_next_board_is_finished():
    game = Game()
    # X wins board 0 with its last move in cell 0, which would send O back to board 0.
    for move in [(0, 1), (1, 0), (0, 2), (2, 0), (0, 0)]:
        game.play(*move)
    assert game.big.cells[0] == "X"
    assert game.open_boards() == [1, 2, 3, 4, 5, 6, 7, 8]


@pytest.mark.parametrize("seed", range(300))
def test_random_games_always_end(seed):
    rng, game, turns = random.Random(seed), Game(), 0
    while not game.result:
        player = game.player
        game.play(*rng.choice(game.moves()))
        turns += 1
        assert game.player != player
    assert turns <= 81 and game.moves() == []


def test_play_in_the_terminal(monkeypatch, capsys):
    rng, state = random.Random(1), {}

    class Watched(Game):
        def __init__(self):
            super().__init__()
            state["game"], state["asked"] = self, False

    def answer(prompt):
        if not state["asked"]:  # one wrong answer first
            state["asked"] = True
            return "banana"
        moves = state["game"].moves()
        if "cell" in prompt and len({b for b, _ in moves}) > 1:
            moves = [m for m in moves if m[0] == state["board"]]
        board, cell = rng.choice(moves)
        if "board" in prompt:
            state["board"] = board
            return str(board + 1)
        return str(cell + 1)

    monkeypatch.setattr(main, "Game", Watched)
    monkeypatch.setattr("builtins.input", answer)
    main.main()
    out = capsys.readouterr().out
    assert "Choose one of" in out
    assert "wins!" in out or "draw" in out
