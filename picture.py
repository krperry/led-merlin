"""Draws LED Merlin: the red machine with its eleven lights, and the grids of
the extended puzzles."""
import pygame

from device import GREEN, Device
from handheld import BLINK
from panel import BLACK, BOARD, RED, WHITE, YELLOW

RED_CASE = (176, 30, 36)
KEYS = {n: getattr(pygame, f"K_{n}") for n in range(10)} | {
    10: pygame.K_MINUS}


def spot(button: int) -> tuple[int, int]:
    """Where a button is on the machine."""
    row, column = ((button + 2) // 3, (button - 1) % 3) if (
        0 < button < 10) else (0 if button == 0 else 4, 1)
    return 600 + (column - 1) * 78, 236 + row * 62


class Board(Device):
    CASE, TRIM = (38, 40, 48), (214, 84, 80)

    def merlin(self, surface, lights, phase, name, rings) -> None:
        self.body(surface, (440, 138, 320, 556), RED_CASE, radius=90)
        for i in range(3):               # the loudspeaker
            pygame.draw.rect(surface, BLACK, (560, 156 + i * 12, 80, 5),
                             border_radius=2)
        self.lens(surface, (478, 200, 244, 318), radius=40)
        for button in range(11):
            x, y = spot(button)
            kind = lights.get(button)
            on = kind is not None and (kind != BLINK or phase)
            pygame.draw.circle(surface, (96, 24, 28), (x, y), 26)
            pygame.draw.circle(surface, WHITE if self.contrast
                               else (170, 70, 70), (x, y), 26, 2)
            if on:
                self.light(surface, (x, y), "dot", RED, 19)
            self.text(surface, str(button), (x, y), 20,
                      BLACK if on and self.contrast else WHITE)
            if kind == BLINK and rings:  # not only told by its blinking
                pygame.draw.circle(surface, YELLOW, (x, y), 31, 3)
            self.hot.append((pygame.Rect(x - 26, y - 26, 52, 52),
                             KEYS[button]))
        for i, (words, key) in enumerate((
                ("NEW\nGAME", pygame.K_n), ("SAME\nGAME", pygame.K_m),
                ("HIT\nME", pygame.K_h), ("COMP\nTURN", pygame.K_c))):
            self.key(surface, (498 + i % 2 * 108, 530 + i // 2 * 62, 96, 50),
                     words, key, size=16)
        self.words(surface, name, (90, 360, 320, 90), 34)
        if rings:
            self.words(surface, "A yellow ring marks a light that blinks.",
                       (800, 360, 300, 120), 22)

    COLORS = {"red": RED, "yellow": YELLOW, "green": GREEN,
              "dim": (130, 90, 90)}

    def grid(self, surface, size, at, look) -> None:
        gap = min(104, 520 // size)
        left = BOARD.centerx - gap * size // 2
        top = BOARD.centery - gap * size // 2
        self.box = pygame.Rect(left, top, gap * size, gap * size)
        for row in range(size):
            for column in range(size):
                x, y = left + column * gap, top + row * gap
                box = pygame.Rect(x + 4, y + 4, gap - 8, gap - 8)
                pygame.draw.rect(surface, (30, 22, 28), box, border_radius=8)
                shape, color, text = look((row, column))
                color = self.COLORS[color]
                if shape not in ("none", "frame"):
                    self.light(surface, box.center, shape, color, gap // 4)
                if shape == "frame":
                    pygame.draw.rect(surface, self.lit(color),
                                     box.inflate(-12, -12), 4,
                                     border_radius=6)
                if text:
                    self.segments_at(surface, box.center, text, gap // 5,
                                     color)
                if (row, column) == at:
                    pygame.draw.rect(surface, WHITE, box.inflate(4, 4), 4,
                                     border_radius=8)
                    self.hot.append((box, pygame.K_RETURN))

    def sums(self, surface, game) -> None:
        """The sum that every row and column must have."""
        gap = self.box.w // game.size
        for n in range(game.size):
            for axis, want in ((0, game.rows[n]), (1, game.columns[n])):
                place = ((self.box.right + 60, self.box.y + n * gap + gap // 2)
                         if axis == 0 else
                         (self.box.x + n * gap + gap // 2,
                          self.box.bottom + 40))
                self.text(surface, f"{game.now(axis, n)} / {want}", place,
                          26, GREEN if game.now(axis, n) == want else WHITE)

    def signals(self, surface, count, lit) -> None:
        gap = 1040 // count
        for n in range(count):
            place = (BOARD.x + 40 + gap // 2 + n * gap, BOARD.centery)
            size = min(60, gap // 2 - 6)
            pygame.draw.circle(surface, (120, 120, 126), place, size + 4, 3)
            if n == lit:
                self.light(surface, place, "dot", RED, size)
            self.text(surface, str((n + 1) % 10), (place[0], place[1] + 100),
                      34)
            self.hot.append((pygame.Rect(place[0] - size, place[1] - size,
                                         size * 2, size * 2),
                             KEYS[(n + 1) % 10]))

    def windows(self, surface, shown) -> None:
        for i, (label, number) in enumerate(shown):
            self.window(surface, (190 + i * 272, 300), label,
                        f"{number:>3}", 50)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, RED_CASE, (0, 0, 1024, 1024), border_radius=260)
    pygame.draw.rect(big, BLACK, (150, 150, 724, 724), border_radius=130)
    for n in range(9):
        place = 292 + n % 3 * 220, 292 + n // 3 * 220
        pygame.draw.circle(big, (110, 26, 30) if n == 4 else (255, 70, 70),
                           place, 82)
