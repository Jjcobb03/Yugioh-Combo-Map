from yugioh.cards.card import Card

def test_card_creation():
    card = Card(name="Dark Magician", card_type="Monster")
    assert card.name == "Dark Magician"
    assert card.card_type == "Monster"