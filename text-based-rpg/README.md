# Text-Based RPG

A small terminal RPG written in Python. Create a character, buy weapons from a trader with your starting gold, then face off in turn-based combat against either a Battle Mage or a Knight.

> **This game was written entirely by me (Joe Livesey). No AI was used to write any part of the code.**

## How to play

```bash
python text_based_game.py
```

You'll be prompted for:

- A character name and short description
- Sex — `Male` or `Female` (case-sensitive)
- Race — `Human`, `Elf`, or `Orc` (case-sensitive)

After character creation you'll meet a trader who sells `Sword`, `Axe`, and `Mace` (also case-sensitive). Buy what your gold allows, then pick `Battle Mage` or `Knight` as your opponent and attack until someone's health hits zero.

## Sample output

The opening of the game — character creation through stat rolls:

```
Please type your name: Aragorn
Please type a brief description: A wanderer from the north
Please type your sex (Male or Female): Male
You chose Male!
Please type your race (Human, Elf, or Orc): Human
You chose Human!
XXXXXXXXXXXXXXXXXX
XXXOOXXXOOXXXOOXXX
Welcome to the realm Aragorn!
Some information about you: A wanderer from the north
You chose the Male Human.
It's time for your journey to begin!
XXXOOXXXOOXXXOOXXX
XXXXXXXXXXXXXXXXXX
Press enter to continue!
-------------------------------------------------------------
CHARACTER BUILD FOR MALE HUMAN
{'Strength': 7, 'Dexterity': 4, 'Charisma': 8, 'Gold': 18}
CHARACTER STATS FOR MALE HUMAN
{'Health': 25, 'Magic': 14, 'Armor': 17}
```

*Stat values are randomly rolled and will be different every run.*

## Features

- Character creation with three races (Human, Elf, Orc) and two sexes
- Random rolls for Strength, Dexterity, Charisma, and starting Gold
- Random Health, Magic, and Armor stats
- A weapons trader selling Sword, Axe, and Mace
- Turn-based combat with dexterity-based hit chance
- Two opponents to choose from: Battle Mage (Sword) or Knight (Lance)

## Requirements

- Python 3.x
- No external dependencies — uses only the standard library's `random` module
