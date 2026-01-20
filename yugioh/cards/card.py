from dataclasses import dataclass

@dataclass(frozen=True)
class Card:
    name: str
    card_type: str