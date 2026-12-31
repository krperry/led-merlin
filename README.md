# LED Merlin

Parker Brothers' Merlin of 1978, made again for blind and sighted players. You
can play it entirely by ear. Sighted players get the red machine with its
eleven lights. Both play the same games by the same rules.

All six games are here: Tic-Tac-Toe, Music Machine, Echo, Blackjack 13, Magic
Square and Mindbender. Then there are newer puzzles.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-merlin/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

### Tic-Tac-Toe

Your squares are the buttons 1 to 9. Get three in a row before Merlin does.
Your squares blink, and Merlin's are steady.

Press a square, then press C for Merlin's turn. To let Merlin start, press C
first. Button 10 blinks while the board is empty.

| Key | What it does |
|---|---|
| 0 to 9 | Press that button |
| Minus or T | Press button 10 |
| N, then 1 to 6 | New Game: choose another of the six |
| M | Same Game: start this one again |
| H | Hit Me |
| C | Computer Turn |
| L | The lights |
| S | Where you are in the game |

### Music Machine

Play a tune of up to 48 notes, and Merlin plays it back. Buttons 2 to 9 are
do, re, mi, fa, sol, la, ti, do. Button 1 is a low sol, 10 is a high re, and 0
is a rest.

Press C to hear your tune, as often as you like. After that you can play
along, but nothing more is learned. M clears the tune.

The keys are the same as above.

### Echo

Merlin plays a tune, and you play it back. First press 1 to 9 for the number
of notes. Press C to hear the tune.

Then press the same buttons in the same order. A wrong button buzzes, and you
go on with the next note. At the end you see how many you got wrong.

C plays the tune again and lets you start over. Learn the sounds, in Help, has
the note of each button.

The keys are the same as above.

### Blackjack 13

Get closer to 13 than Merlin, but not over it. There are ten cards, 1 to 10,
and each is there only once. You both start with one card. Yours blinks, and
Merlin's is steady.

H is Hit Me: one more card. C is Computer Turn: you stay, and Merlin draws
until it has 10 or more. Over 13 is a bust, and that loses at once.

You start with 5 chips, and each hand is worth one. M deals the next hand and
first shows your chips. With 10 chips you have broken the bank. With none,
Merlin has.

The keys are the same as above.

### Magic Square

Make a square of light: 1, 2, 3, 4, 6, 7, 8 and 9 on, and 5, in the middle,
off. Every button turns some lights over: those that are on go off, and those
that are off go on.

A corner turns its corner of four lights. Button 1 turns 1, 2, 4 and 5. The
middle of a side turns its whole side. Button 2 turns 1, 2 and 3. Button 5
turns a cross: 2, 4, 5, 6 and 8.

The order of the presses never matters, and pressing a button twice changes
nothing. If all lights are off, button 10 blinks.

The keys are the same as above.

### Mindbender

Merlin hides a number, and you find it. First press 1 to 9 for how many digits
it has. The digits are 1 to 9 and may repeat.

Then type a guess of that length. A blinking light is a digit in the right
place. A steady light is a digit that belongs in another place. If there are
none, button 10 blinks.

The lights start at button 1, so they only count. They do not tell which
digits are right. When all of them blink, you have it.

G tells your last guesses. The machine left it to you to write them down.

| Key | What it does |
|---|---|
| 0 to 9 | Press that button |
| Minus or T | Press button 10 |
| N, then 1 to 6 | New Game: choose another of the six |
| M | Same Game: start this one again |
| H | Hit Me |
| C | Computer Turn |
| L | The lights |
| S | Where you are in the game |
| G | Your guesses |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original games

- **Tic-Tac-Toe:** three in a row against Merlin
- **Music Machine:** play a tune and hear it again
- **Echo:** repeat a tune of 1 to 9 notes
- **Blackjack 13:** closer to 13 than Merlin, for chips
- **Magic Square:** turn lights over until they make a square
- **Mindbender:** find a secret number

Options:

- **Speed of the machine:** regular; slow; slowest. At first regular. How fast
  its lights and tunes go.

### The extended games

- **Four in a line:** a longer Tic-Tac-Toe on a bigger grid, against the
  computer
- **Four in a line, two players:** the same for two people
- **Signal recall:** a row of signals that grows
- **Signal recall, backward:** the same, with the last signal first
- **Light switch:** make all squares dark
- **Number target:** keep or skip numbers to reach a target
- **Signal paths:** find a way over the numbers 1, 2, 3
- **Sum grid:** switch numbers off until all sums are right, on 3 by 3 squares
- **Big sum grid:** the same on 4 by 4 squares
- **Tone pad:** an instrument that remembers what you play
- **Daily puzzle:** a light switch, a path or a sum grid, chosen by the date
  on this computer. It is the same for everyone on that day and needs no
  network.

Options:

- **Computer players:** easy; regular; hard. At first regular. How well the
  computer plays Four in a line.
- **Computer speed:** slow; regular; fast. At first regular. How long it waits
  before its turn.
- **Size of the line game:** 5; 4. At first 5.
- **Size of the light and path puzzles:** 4; 5; 6. At first 4.
- **Signal speed:** slow; regular; fast. At first regular.
- **Tempo of the tone pad:** slow; regular; fast. At first regular.
- **Practice:** Magic square, free; Slow recall; Small light switch.

## How to play the extended games

### Four in a line

Two players take turns to mark a square. The first with four in a line wins:
across, down or slanting. The grid is 5 by 5, or 4 by 4.

Go to a square with the arrows and press Enter. G reads the grid, and R tells
the last moves. You play X, and the computer plays O. With two players, X
starts.

| Key | What it does |
|---|---|
| Arrows | Go to another square |
| Enter or Space | Press this square |
| Home | Go to the first square |
| G | The whole grid, row by row |
| L | This square |
| S | Score or moves |

### Signal recall

Five signals come in a row, and you repeat them with the keys 1 to 5. After
each right answer the row starts again and is one longer. One mistake ends the
game.

Each signal has its own note and its own number of beats: signal 3 is three
quick beats. The backward game wants the last signal first.

| Key | What it does |
|---|---|
| 1 to 5 | Repeat a signal |
| Enter | Start |
| S | How long the row is |

### Light switch

Make all squares dark. A press turns over that square and the ones above,
below, left and right of it: on becomes off, and off becomes on.

Every puzzle can be solved, because it was made by pressing squares. The order
never matters, and pressing a square twice changes nothing. X starts the same
puzzle again.

| Key | What it does |
|---|---|
| Arrows | Go to another square |
| Enter or Space | Press this square |
| Home | Go to the first square |
| G | The whole grid, row by row |
| L | This square |
| S | Score or moves |
| X | The same puzzle from the start |

### Number target

Numbers come from a bag that has 1 to 9 twice. Keep a number or skip it. The
numbers you keep are added up. Come as close to the target as you can, but
never go over it.

You see eight numbers at most. Exactly on the target gives 20 points. One
below gives 9, two below 8, and so on. Over it gives none. A game has five
rounds.

K or Enter keeps the number, X skips it, and E ends the round.

| Key | What it does |
|---|---|
| K or Enter | Keep the number |
| X | Skip the number |
| E | End the round |
| S | Target, total and score |
| K after a round, or Enter | Next round |

### Signal paths

Walk from the top left corner to the bottom right corner. Each square has a
number from 1 to 3. You start on a 1, and your steps must go on 2, 3, 1, 2, 3
and so on.

Go to a square next to the end of your path and press Enter. You cannot use a
square twice. Pressing the square before the end takes one step back. There is
always a way, but there are dead ends.

P tells your path and the number you need.

| Key | What it does |
|---|---|
| Arrows | Go to another square |
| Enter or Space | Press this square |
| Home | Go to the first square |
| G | The whole grid, row by row |
| L | This square |
| S | Score or moves |
| P | Your path and the next number |

### Sum grid

This puzzle is new. Every square has a number from 1 to 9, and all are on.
Switch some off, until the numbers that are on give the sum that is asked for
in every row and every column.

Enter switches a square off or on again. T tells the sums, and what you have
now.

| Key | What it does |
|---|---|
| Arrows | Go to another square |
| Enter or Space | Press this square |
| Home | Go to the first square |
| G | The whole grid, row by row |
| L | This square |
| S | Score or moves |
| T | The sums of the rows and columns |

### Tone pad

An instrument with ten notes. Play with the keys 1 to 9 and 0. It remembers up
to 60 notes.

P plays them back at an even beat, and P again stops. The tempo is in Options.
Delete takes away the last note, and X clears all. There are no tunes in it,
only what you play.

| Key | What it does |
|---|---|
| 1 to 9, and 0 | Play a note |
| P or Enter | Play back |
| Delete | Take away the last note |
| X | Clear all |
| S | How many notes it has |

## Practice

Practice is in Options, when Game type is extended.

- **Magic square, free:** the Magic Square, but it goes on after you found it
- **Slow recall:** signal recall at the slowest speed, without a high score
- **Small light switch:** light switch on 3 by 3 squares

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### Tic-Tac-Toe, Music Machine, Echo, Blackjack 13, Magic Square

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go to one of the eleven buttons. A presses it. |
| A | Press the button that you chose. If you chose none: Computer Turn. |
| Right trigger | Computer Turn. |
| B | Hit Me. |
| X | The lights. |
| Y | Where you are in the game. |
| Left bumper | New Game: choose another of the six. |
| Right bumper | Same Game: start this one again. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Press button 10. |

### Mindbender

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go to one of the eleven buttons. A presses it. |
| A | Press the button that you chose. If you chose none: Computer Turn. |
| Right trigger | Computer Turn. |
| B | Hit Me. |
| X | The lights. |
| Y | Your guesses. |
| Left bumper | New Game: choose another of the six. |
| Right bumper | Same Game: start this one again. |
| Left trigger | Where you are in the game. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Press button 10. |

### Four in a line

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go to another square. |
| A | Press this square. |
| X | This square. |
| Y | The whole grid, row by row. |
| Right bumper | Score or moves. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Go to the first square. |

### Signal recall

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose a character to type. A types it. Repeat a signal. |
| A | Type the character that you chose. If you chose none: Start. |
| Right trigger | Start. |
| Right bumper | How long the row is. |

### Light switch

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go to another square. |
| A | Press this square. |
| B | The same puzzle from the start. |
| X | This square. |
| Y | The whole grid, row by row. |
| Right bumper | Score or moves. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Go to the first square. |

### Number target

| Control | What it does |
| --- | --- |
| A | Keep the number. |
| B | Skip the number. |
| Y | End the round. |
| Right bumper | Target, total and score. |

### Signal paths

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go to another square. |
| A | Press this square. |
| B | Your path and the next number. |
| X | This square. |
| Y | The whole grid, row by row. |
| Right bumper | Score or moves. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Go to the first square. |

### Sum grid

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go to another square. |
| A | Press this square. |
| B | The sums of the rows and columns. |
| X | This square. |
| Y | The whole grid, row by row. |
| Right bumper | Score or moves. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Go to the first square. |

### Tone pad

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose a character to type. A types it. Play a note. |
| A | Type the character that you chose. If you chose none: Play back. |
| Right trigger | Play back. |
| B | Take away the last note. |
| X | Clear all. |
| Right bumper | How many notes it has. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Merlin`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDMerlinSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `classic.py`: the rules of the six original games, with no sound, picture or
  keys
- `handheld.py`: their keys, words and sounds
- `game.py`: the rules of the extended puzzles
- `extended.py`: their keys, words and sounds
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Merlin is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Parker Brothers or Hasbro,
and contains no part of their programs, manuals, recordings or artwork.
