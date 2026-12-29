from pokemon_packs_opening_simulator.card import Card
from pokemon_packs_opening_simulator.pack import Pack

from pathlib import Path


def create_cards(pack: Pack, jpg_folder: Path):
    cards = []

    for file_path in jpg_folder.glob("*.jpg"):
        new_card = Card.from_file(file_path, pack)
        cards.append(new_card)

    return cards

if __name__ == "__main__":
    cards = create_cards(Pack("Delta Reign"), jpg_folder=Path("./data/delta-reign"))
    print(cards)