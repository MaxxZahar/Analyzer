import random


class Deck:

    suits = ["clubs", "diamonds", "hearts", "spades"]
    values = ["2", "3", "4", "5", "6", "7", "8", "9", "T", "J", "Q", "K", "A"]

    def __init__(self):
        self.deck = []
        id = 1
        for suit in self.suits:
            for value in self.values:
                card = {"suit": suit, "value": value, "status": "active", "id": id}
                self.deck.append(card)
                id += 1
        random.shuffle(self.deck)

    def show_deck(self):
        print(self.deck)


class Deal:

    def __init__(self, deck):
        self.north = deck[:13]
        self.north.sort(reverse=True, key=lambda card: card["id"])
        self.east = deck[13:26]
        self.east.sort(reverse=True, key=lambda card: card["id"])
        self.south = deck[26:39]
        self.south.sort(reverse=True, key=lambda card: card["id"])
        self.west = deck[39:]
        self.west.sort(reverse=True, key=lambda card: card["id"])

    def __str__(self):
        result_string = "N:"

        def one_side_hand(side):
            s = ""
            current_suit = 0
            i = 0
            suits = Deck.suits.copy()
            suits.reverse()
            while i < len(side) or current_suit > 3:
                if side[i]["suit"] == suits[current_suit]:
                    s += side[i]["value"]
                    i += 1
                else:
                    s += "."
                    current_suit += 1
            dots = s.count(".")
            if dots < 3:
                s += "." * 3 - dots
            return s

        return (
            result_string
            + one_side_hand(self.north)
            + " "
            + one_side_hand(self.east)
            + " "
            + one_side_hand(self.south)
            + " "
            + one_side_hand(self.west)
        )


deck = Deck()

deal = Deal(deck.deck)

print(deal)
