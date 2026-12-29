"""The extended puzzles and their keys."""
import pygame
import pytest
from helpers import make_app, run_for

from classic import DONE                                       # noqa: F401
from game import (THEY, YOU, BigLine, LightSwitch, Paths, Recall, SumGrid,
                  Target, TonePad)
from main import DAILY, App
from players import OVER


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


@pytest.mark.parametrize("size, lines", ((4, 10), (5, 28)))
def test_every_line_of_four_wins(size, lines):
    found = BigLine(size=size).lines
    assert len(found) == lines
    for line in found:
        game = BigLine(size=size, two=True)
        for at in line[:3]:
            game.cells[at] = YOU
        game.press(line[3])
        assert game.state == OVER and game.winner == YOU


def test_the_computer_wins_and_blocks():
    for mine in (THEY, YOU):
        game = BigLine(level=2)
        for column in range(3):
            game.cells[0, column] = mine
        game.turn = THEY
        game.step()
        assert game.cells[0, 3] == THEY


@pytest.mark.parametrize("level", (0, 1, 2))
def test_whole_games_end(level):
    for seed in range(8):
        game = BigLine(seed, 5, level)
        while game.state != OVER:
            free = [at for at, who in game.cells.items() if not who]
            game.press(free[seed % len(free)])
            game.press(free[0])          # taken, or not our turn
            game.update(1)
        marks = list(game.cells.values())
        assert marks.count(YOU) - marks.count(THEY) in (0, 1)


@pytest.mark.parametrize("size", (3, 4, 5, 6))
def test_light_switch(size):
    game = LightSwitch(5, size)
    assert any(game.cells.values())
    before = dict(game.cells)
    game.press((1, 1))
    assert sum(before[at] != game.cells[at] for at in before) == 5
    game.press((1, 1))
    assert game.cells == before and game.moves == 2
    game.press((0, 0))
    game.restart()
    assert game.cells == before and game.moves == 0


def test_light_switch_can_be_solved_by_its_own_presses():
    game = LightSwitch(9)
    pressed = []
    game.cells = dict.fromkeys(game.cells, 0)
    turn = game.turn
    game.turn = lambda at: (pressed.append(at), turn(at))
    game.scramble()
    game.turn = turn
    for at in pressed:
        if game.state != OVER:
            game.press(at)
    assert game.state == OVER


@pytest.mark.parametrize("size", (4, 5, 6))
def test_there_is_always_a_path(size):
    for seed in range(20):
        game = Paths(seed, size)
        stack = [(game.start,)]
        while stack:
            path = stack.pop()
            if path[-1] == game.goal:
                break
            stack += [(*path, at) for at in game.near(path[-1])
                      if at not in path
                      and game.cells[at] == len(path) % 3 + 1]
        else:
            pytest.fail("no way")
        for at in path[1:]:
            game.press(at)
        assert game.state == OVER


def test_paths_refuse_wrong_steps():
    game = Paths(1)
    game.press((3, 3))
    assert game.take_events() == [("too far",)]
    game.cells[0, 1] = 1
    game.press((0, 1))
    assert game.take_events() == [("wrong number", 1, 2)]
    game.cells[0, 1] = 2
    game.press((0, 1))
    game.press((0, 0))
    assert game.path == [(0, 0)]


def test_sum_grid():
    for seed in range(20):
        game = SumGrid(seed)
        assert game.state != OVER
        assert sum(game.rows) == sum(game.columns)
        cells = list(game.cells)
        for picks in range(512):
            on = {at: picks >> n & 1 for n, at in enumerate(cells)}
            if ([game.total(on, 0, n) for n in range(3)] == game.rows and
                    [game.total(on, 1, n) for n in range(3)]
                    == game.columns):
                break
        for at in cells:
            if not on[at] and game.state != OVER:
                game.press(at)
        assert game.state == OVER


@pytest.mark.parametrize("backward", (False, True))
def test_recall_grows_until_a_mistake(backward):
    game = Recall(3, 0.1, backward)
    game.go_on()
    for length in range(2, 7):
        game.press(0)                    # not yet: it still plays
        while game.state != "answer":
            game.update(0.1)
        assert len(game.row) == length
        for signal in list(game.wanted):
            game.press(signal)
    assert game.best == 6
    while game.state != "answer":
        game.update(0.1)
    game.press((game.wanted[0] + 1) % 5)
    assert game.state == OVER


def test_target_rounds():
    game = Target(2)
    while game.state != OVER:
        assert 18 <= game.target <= 30
        assert len(game.bag) == 17
        while game.state == "play":
            game.choose(game.total + game.number <= game.target)
        assert game.total <= game.target
        game.go_on()
    assert game.round == 5 and game.score > 0
    game = Target(2)
    game.target = 1
    game.number = 5
    game.choose(True)
    assert game.score == 0 and game.state == "between"


def test_tone_pad():
    game = TonePad()
    for note in (1, 5, 10):
        game.press(note)
    game.rub_out()
    game.take_events()
    game.play()
    game.press(7)                        # not while it plays
    game.update(3)
    assert game.take_events() == [("note", 1), ("note", 5), ("stopped",)]
    game.play()
    game.halt()
    assert not game.playing
    game.clear()
    game.play()
    assert game.tune == [] and not game.playing
    for _ in range(70):
        game.press(1)
    assert len(game.tune) == game.MOST


@pytest.mark.parametrize("line", [*App.PLAYS, DAILY])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    questions = app.now.questions()
    before = app.game.state
    for key in questions:
        app.key(key)
        assert len(app.spoken[-1]) > 4
    assert app.game.state == before
    app.draw()
    for contrast in ("on", "off"):
        app.set_option("High contrast", contrast)
        app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


def test_the_daily_puzzle_is_the_same_for_all(app):
    app.start_daily()
    first = dict(app.game.cells)
    app.start_daily()
    assert app.game.cells == first


def test_the_grid_is_told_as_it_is(app):
    app.start_play("Light switch", 4)
    app.key(pygame.K_LEFT)
    assert app.played[-1][1] == "edge"
    app.key(pygame.K_RIGHT)
    assert "row 1, column 2" in app.spoken[-1]
    was = app.game.cells[0, 1]
    app.key(pygame.K_RETURN)
    run_for(app, 1)
    assert app.game.cells[0, 1] != was
    assert app.spoken[-1].startswith("Off" if was else "On")


def test_the_mouse_presses_what_it_shows(app):
    app.start_play("Magic Square", 4)
    run_for(app, 2)
    app.draw()
    box = next(box for box, key in app.panel.hot if key == pygame.K_5)
    area = app.picture_area()
    app.click((area.x + box.centerx * area.w // 1200,
               area.y + box.centery * area.h // 900))
    assert app.game.presses == 1


def test_a_finished_puzzle_goes_back_to_the_menu(app):
    app.start_play("Light switch", 4)
    app.game.cells = dict.fromkeys(app.game.cells, 0)
    app.game.turn((0, 0))
    app.key(pygame.K_RETURN)
    run_for(app, 2)
    assert "All dark" in app.spoken[-1] and app.records["lights"] == 1
    app.key(pygame.K_RETURN)
    assert app.page == "Main menu" and app.game is None
