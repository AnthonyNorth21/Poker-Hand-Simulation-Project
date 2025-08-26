
# Poker Game

A simple command-line poker game simulation in Python. This game allows a player to draw and replace cards from a five-card hand, then evaluates and classifies the resulting hand based on standard poker rules.

## Features

* Full 52-card deck using suits and ranks
* Automatically shuffles the deck before each hand
* Deals 5 random cards to the player
* Allows the player to replace selected cards once
* Evaluates and classifies the final hand using poker hand rankings
* Identifies hand types such as Royal Flush, Full House, Two Pair, etc.
* Clean, interactive user interface through the terminal

## How It Works

1. The program starts by greeting the player and creating a new shuffled deck
2. A five-card hand is dealt and displayed
3. The player is prompted to optionally replace any number of cards by specifying their positions (1 to 5)
4. After the draw, the final hand is displayed
5. The hand is evaluated and classified (e.g., Flush, Two Pair, High Card)
6. The player is asked whether they want to play another round

## Sample Interaction

Welcome to the Poker Game!

Your initial hand:
J of Hearts, 3 of Clubs, A of Spades, 7 of Diamonds, 5 of Hearts

Enter the card positions (1-5) to replace (e.g., 1,3,5), or press Enter to keep all: 2,4

Your final hand after the draw:
J of Hearts, 9 of Clubs, A of Spades, Q of Diamonds, 5 of Hearts

Your hand is a: High Card

Play again? (y/n): y

## Poker Hand Rankings (Implemented)

* Royal Flush
* Straight Flush
* Four of a Kind
* Full House
* Flush
* Straight
* Three of a Kind
* Two Pair
* One Pair
* High Card

## Code Overview

**Suit and Rank Enums**
Define the suits (Hearts, Diamonds, Clubs, Spades) and ranks (2 to Ace) of a standard deck.

**Card class**
Represents a single card with a suit and rank.

**Deck class**
Handles deck creation, shuffling, and dealing cards.

**Hand evaluation functions**

* `classify_hand` determines the hand type
* `is_flush`, `is_straight`, and related helpers support evaluation
* `get_hand_ranks` is used to rank cards numerically

**Game logic**

* `poker_game()` contains the main game loop
* Allows replaying until the user chooses to quit
