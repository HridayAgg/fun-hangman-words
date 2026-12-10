---
id: fun-hangman-words
title: A terminal hangman game over a built-in word list
stack: python
priority: 3
status: draft
acceptance:
  - a complete game can be played from stdin/stdout with letter guesses and a miss counter
  - correct guesses reveal every occurrence of the letter; repeated guesses are rejected without penalty
  - the 7th wrong guess ends the game in a loss and prints the word; guessing the word ends it in a win
  - `python3 -m pytest` covers word selection bounds, reveal logic, repeat-guess handling and win/loss transitions
---

## What it is

A CLI hangman game: pick a word from a built-in list, guess letters one at a time, track wrong guesses against a 7-miss limit, reveal the word on win or loss.

## Prove

Prove: `python3 -m pytest` passes; include a README section with usage examples.
