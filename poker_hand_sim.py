import random
from enum import Enum, auto
from typing import List, Optional


class Suit(Enum):
    HEARTS = 'Hearts'
    DIAMONDS = 'Diamonds'
    CLUBS = 'Clubs'
    SPADES = 'Spades'


class Rank(Enum):
    TWO = '2'
    THREE = '3'
    FOUR = '4'
    FIVE = '5'
    SIX = '6'
    SEVEN = '7'
    EIGHT = '8'
    NINE = '9'
    TEN = '10'
    JACK = 'J'
    QUEEN = 'Q'
    KING = 'K'
    ACE = 'A'

    @property
    def value_numeric(self) -> int:
        """Numeric value for comparison."""
        values = {
            '2': 2, '3': 3, '4': 4, '5': 5, '6': 6,
            '7': 7, '8': 8, '9': 9, '10': 10,
            'J': 11, 'Q': 12, 'K': 13, 'A': 14,
        }
        return values[self.value]


class Card:
    def __init__(self, suit: Suit, rank: Rank):
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        return f"{self.rank.value} of {self.suit.value}"

    def __repr__(self):
        return str(self)


class Deck:
    def __init__(self):
        self.cards: List[Card] = [Card(suit, rank) for suit in Suit for rank in Rank]
        self.shuffle()

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def deal(self, num_cards: int) -> List[Card]:
        if num_cards > len(self.cards):
            raise ValueError("Not enough cards to deal.")
        dealt = self.cards[:num_cards]
        self.cards = self.cards[num_cards:]
        return dealt


def display_hand(hand: List[Card]) -> str:
    return ', '.join(str(card) for card in hand)


def get_hand_ranks(hand: List[Card]) -> List[int]:
    return sorted([card.rank.value_numeric for card in hand], reverse=True)


def is_flush(hand: List[Card]) -> bool:
    suits = [card.suit for card in hand]
    return len(set(suits)) == 1


def is_straight(hand: List[Card]) -> bool:
    ranks = get_hand_ranks(hand)
    # Handle Ace low straight (A,2,3,4,5)
    if ranks == [14, 5, 4, 3, 2]:
        return True
    return all(ranks[i] - 1 == ranks[i+1] for i in range(len(ranks) - 1))


def classify_hand(hand: List[Card]) -> str:
    ranks = [card.rank.value_numeric for card in hand]
    rank_counts = {rank: ranks.count(rank) for rank in set(ranks)}
    counts = sorted(rank_counts.values(), reverse=True)

    flush = is_flush(hand)
    straight = is_straight(hand)

    if straight and flush and max(ranks) == 14:
        return "Royal Flush"
    if straight and flush:
        return "Straight Flush"
    if counts == [4, 1]:
        return "Four of a Kind"
    if counts == [3, 2]:
        return "Full House"
    if flush:
        return "Flush"
    if straight:
        return "Straight"
    if counts == [3, 1, 1]:
        return "Three of a Kind"
    if counts == [2, 2, 1]:
        return "Two Pair"
    if counts == [2, 1, 1, 1]:
        return "One Pair"
    return "High Card"


def get_replacement_indices(input_str: str, hand_size: int = 5) -> List[int]:
    try:
        replacements = input_str.split(',')
        indices = []
        for r in replacements:
            r = r.strip()
            if not r:
                continue
            idx = int(r) - 1
            if 0 <= idx < hand_size:
                indices.append(idx)
        return sorted(set(indices))
    except Exception:
        return []


def poker_game():
    print("Welcome to the Poker Game!")

    while True:
        deck = Deck()
        hand = deck.deal(5)

        print("\nYour initial hand:")
        print(display_hand(hand))

        replacements = input("\nEnter the card positions (1-5) to replace (e.g., 1,3,5), or press Enter to keep all: ")
        if replacements.strip():
            replacement_indices = get_replacement_indices(replacements)
            for index in replacement_indices:
                hand[index] = deck.deal(1)[0]

            print("\nYour final hand after the draw:")
            print(display_hand(hand))
        else:
            print("\nYou kept your original hand.")

        hand_type = classify_hand(hand)
        print(f"\nYour hand is a: {hand_type}")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    poker_game()

