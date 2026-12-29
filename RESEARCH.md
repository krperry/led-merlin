# Research

The games that Play starts are those of Parker Brothers' Merlin of 1978. This
says what is known about it, how it was found, and what is a guess.

## Sources

Read in December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-ParkerBros-Merlin)
- **MAME:** notes on the circuit and the layout in
  [hh_tms1k.cpp](https://github.com/mamedev/mame/blob/master/src/mame/handheld/hh_tms1k.cpp).
  No program of the machine was used.
- [The Henry Ford
  museum](https://www.thehenryford.org/collections/explore/artifact/298500)

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Buttons | 11 with lights: 0, then 1 to 9 in three rows, then 10; New Game, Same Game, Hit Me, Comp Turn | manual |
| Tic-Tac-Toe | your squares blink, Merlin's are steady; either may start; 10 blinks on an empty board | manual |
| Music Machine | 2 to 9 are a scale, 1 a low sol, 10 a high re, 0 a rest; 48 notes | manual |
| Echo | 1 to 9 notes; a wrong button buzzes and the tune goes on; the errors are counted | manual |
| Blackjack 13 | cards 1 to 10 once each; 5 chips; Merlin draws below 10; 10 chips break the bank | manual |
| Magic Square | corners turn 4 lights, sides 3, the middle 5; the goal is all but 5 | manual |
| Mindbender | 1 to 9 digits; blinking is right place, steady is another place; 10 is none | manual |

## Guesses and choices

- How well Merlin plays Tic-Tac-Toe. Here it wins and blocks when it can, and
  can be beaten with two threats at once.
- The pitch of the scale, the speed of tunes and all the other sounds
- That every button also sounds in Tic-Tac-Toe, Magic Square and Mindbender
- How an equal hand of Blackjack 13 ends. Here nobody wins a chip.
- The machine tells the number of guesses in Mindbender with Same Game. Here
  it is told when you find the number.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- The keys L, S and G, and the high scores
- The speed option
- The yellow ring around a blinking light, for people who cannot see it blink.
  It goes away with the sounds for blind players.

## The extended puzzles

They are not from any handheld. Four in a line and the light puzzle are old
ideas that belong to nobody. The Sum grid, Signal paths and Number target were
made for this game, with their own numbers and points. The daily puzzle comes
from the date.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
