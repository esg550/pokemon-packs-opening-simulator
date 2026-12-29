from pokemon_packs_opening_simulator.pack import Pack
from pokemon_packs_opening_simulator.card import Card

from pathlib import Path

def load_pack(name: str, folder_path: Path) -> Pack:
    pack = Pack(name)
    cards = [Card.from_file(file_path, pack) for file_path in folder_path.glob("*.jpg")]
    pack.add_cards(cards)
    return pack

def main():
    delta_reign = load_pack("Delta Reign", Path("./data/delta-reign"))
    print(f"Loaded {len(delta_reign.cards)} cards into {delta_reign.name}!\n")

    delta_reign.open_pack(n_cards=10)


if __name__ == "__main__":
    main()
