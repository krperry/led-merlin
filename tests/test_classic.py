"""The six original games, checked against the manual."""
import random
from itertools import product

import pygame
import pytest
from helpers import heard, make_app, run_for

from classic import (BLINK, DONE, LINES, MOST_NOTES, SQUARE, STEADY, TURNS,
                     Blackjack13, Echo, MagicSquare, Mindbender, MusicMachine,
                     TicTacToe, compare)
from handheld import NUMBERS


def settle(game):
    while game.moving or game.waiting_words:
        game.update(0.05)


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


def type_keys(app, text):
    for char in text:
        app.key(pygame.K_MINUS if char == "-" else ord(char))
        run_for(app, 1.5)


# ---- tic-tac-toe ---------------------------------------------------------
@pytest.mark.parametrize("line", LINES)
@pytest.mark.parametrize("kind, winner", ((BLINK, "you"),
                                          (STEADY, "merlin")))
def test_every_line_wins(line, kind, winner):
    game = TicTacToe()
    game.steady = {n: kind for n in line[:2]}
    game.put(line[2], kind)
    assert game.state == DONE and game.winner == winner


def test_a_tie_and_illegal_squares():
    game = TicTacToe()
    assert game.steady == {10: BLINK}
    game.steady = {1: BLINK, 2: STEADY, 3: BLINK, 4: BLINK, 5: STEADY,
                   6: STEADY, 7: STEADY, 8: BLINK}
    game.press(8)
    assert ("taken",) in game.take_events()
    game.press(9)
    assert game.winner == "tie"


def test_merlin_wins_and_blocks_and_waits_its_turn():
    game = TicTacToe()
    game.press(1)
    game.press(2)
    assert ("not your turn",) in game.events and 2 not in game.steady
    game.steady = {1: BLINK, 2: BLINK, 5: STEADY}
    assert game.best() == 3
    game.steady = {1: BLINK, 2: BLINK, 5: STEADY, 4: STEADY}
    assert game.best() == 6
    game = TicTacToe()
    game.computer_turn()                 # either may start
    assert game.marks(STEADY) == {5}


# ---- music and echo ------------------------------------------------------
def test_music_plays_back_and_then_learns_no_more():
    game = MusicMachine()
    for button in (2, 0, 10):
        game.press(button)
        settle(game)
    game.take_events()
    game.computer_turn()
    settle(game)
    assert game.take_events() == [("note", 2), ("note", 0), ("note", 10),
                                  ("played",)]
    game.press(5)
    assert game.tune == [2, 0, 10]


def test_music_holds_48_notes():
    game = MusicMachine()
    for _ in range(MOST_NOTES + 3):
        game.press(4)
        settle(game)
    assert len(game.tune) == MOST_NOTES and ("full",) in game.events


def test_echo_counts_errors_and_goes_on():
    game = Echo(4)
    game.press(5)
    game.computer_turn()
    settle(game)
    tune = game.tune
    assert len(tune) == 5 and all(1 <= n <= 10 for n in tune)
    game.press(tune[0] % 10 + 1)
    for button in tune[1:]:
        game.press(button)
        settle(game)
    assert game.state == DONE and game.errors == 1
    game.computer_turn()                 # again from the start
    settle(game)
    assert game.state == "repeat" and game.errors == 0


# ---- blackjack 13 --------------------------------------------------------
def test_the_ten_cards_are_there_once():
    for seed in range(50):
        game = Blackjack13(seed)
        cards = game.deck + game.you + game.merlin
        assert sorted(cards) == list(range(1, 11)) and game.chips == 5


@pytest.mark.parametrize("you, merlin, winner", (
    ([6, 7], [10], "you"), ([4], [10], "merlin"), ([10], [3, 7], "tie")))
def test_who_wins_a_hand(you, merlin, winner):
    game = Blackjack13()
    game.you, game.merlin, game.deck = you, merlin, []
    game.computer_turn()
    assert game.winner == winner
    assert game.chips == {"you": 6, "merlin": 4, "tie": 5}[winner]


def test_merlin_draws_below_10_and_can_go_bust():
    game = Blackjack13()
    game.you, game.merlin, game.deck = [1], [9], [2, 8]
    game.computer_turn()
    assert game.merlin == [9, 8] and game.winner == "you"
    game = Blackjack13()
    game.you, game.deck = [9], [5]
    game.hit_me()
    assert game.winner == "merlin" and game.chips == 4


def test_the_bank_can_be_broken():
    game = Blackjack13()
    game.chips = 10
    game.new()
    assert game.chips == 5


# ---- magic square --------------------------------------------------------
def test_what_the_buttons_turn():
    assert TURNS[1] == (1, 2, 4, 5) and TURNS[9] == (5, 6, 8, 9)
    assert TURNS[2] == (1, 2, 3) and TURNS[5] == (2, 4, 5, 6, 8)


def test_every_square_can_be_solved():
    reach = set()
    for picks in product((0, 1), repeat=9):
        on = set()
        for button, pick in enumerate(picks, 1):
            if pick:
                on ^= set(TURNS[button])
        reach.add(frozenset(on))
    assert len(reach) == 512             # so any pattern is possible


def test_the_magic_square_is_found_and_dark_shows_10():
    game = MagicSquare(3)
    settle(game)
    game.set(set(SQUARE) ^ set(TURNS[1]))
    game.press(1)
    assert game.state == DONE and game.presses == 1
    game.set(set())
    assert game.steady == {10: BLINK}


# ---- mindbender ----------------------------------------------------------
@pytest.mark.parametrize("secret, guess, clue", (
    ("123", "123", (3, 0)), ("123", "312", (0, 3)), ("112", "221", (0, 2)),
    ("333", "443", (1, 0)), ("456", "123", (0, 0))))
def test_clues(secret, guess, clue):
    assert compare([*map(int, secret)], [*map(int, guess)]) == clue


def test_mindbender_shows_only_counts():
    game = Mindbender(1)
    game.press(3)
    game.secret = [4, 5, 5]
    for button in (4, 1, 5):
        game.press(button)
    assert game.steady == {1: BLINK, 2: BLINK}
    for button in (5, 4, 1):
        game.press(button)
    assert game.steady == {1: STEADY, 2: STEADY}
    for button in (4, 5, 5):
        game.press(button)
    assert game.state == DONE and len(game.tries) == 3


# ---- the machine in the app ----------------------------------------------
def test_new_game_goes_through_all_six(app):
    app.start_play(NUMBERS[0])
    for number, name in enumerate(NUMBERS, 1):
        app.key(pygame.K_n)
        assert name in app.spoken[-1]
        app.key(pygame.K_0 + number)
        assert app.line == name and app.page == "game"
        app.draw()


def test_a_game_of_tic_tac_toe_by_ear(app):
    app.start_play("Tic-Tac-Toe", 2)
    for _ in range(9):
        if app.game.state == DONE:
            break
        app.key(pygame.K_0 + app.game.free()[0])
        run_for(app, 0.5)
        app.key(pygame.K_c)
        run_for(app, 0.5)
    run_for(app, 1.5)
    assert "M plays the same game again" in app.spoken[-1]
    app.key(pygame.K_m)
    assert app.game.steady == {10: BLINK}


def test_echo_can_be_played_by_the_notes_alone(app):
    app.start_play("Echo", 8)
    type_keys(app, "4c")
    run_for(app, 4)
    tune = [note[2] for note in heard(app, "note")][-4:]
    assert tune == app.game.tune
    assert not any(str(tune) in words for words in app.spoken)
    type_keys(app, "".join("-" if n == 10 else str(n) for n in tune))
    assert "No errors" in " ".join(app.spoken)
    assert app.records["echo"] == 4


def test_the_secret_number_is_never_told(app):
    app.start_play("Mindbender", 8)
    type_keys(app, "4")
    app.game.secret = [9, 8, 9, 8]
    type_keys(app, "1234lsg")
    assert "9 8 9 8" not in " ".join(app.spoken)
    assert "0 in place, 0 in another place" in " ".join(app.spoken)


def test_blackjack_through_the_keys(app):
    app.start_play("Blackjack 13", 5)
    run_for(app, 2)
    assert "5 chips" in " ".join(app.spoken)
    app.key(pygame.K_c)
    run_for(app, 2)
    assert app.game.state == DONE and app.game.chips in (4, 5, 6)


def test_the_same_presses_give_the_same_game():
    for maker in (Echo, Mindbender, Blackjack13, MagicSquare):
        ends = []
        for step in (0.01, 0.07):
            game, dice = maker(6), random.Random(1)
            for _ in range(20):
                settle(game)
                game.press(dice.randint(1, 9))
                game.update(step)
            settle(game)
            ends.append((game.steady, game.state))
        assert ends[0] == ends[1]
