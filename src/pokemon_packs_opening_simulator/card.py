from .pack import Pack
from .enums import rarity

import re
from pathlib import Path

class Card:
    def __init__(self, pokemon, rarity: rarity, pack: Pack, image):
        self.pokemon = self.extract_pokemon_name(pokemon)
        self.rarity = rarity
        self.pack = pack
        self.image = image

    def __str__(self):
        return f"{self.pokemon} {self.rarity} {self.pack}"
    
    def extract_pokemon_name(self, card_name):
        # Strip prefixes like "Mega " and suffixes like " ex", " V", " GX", " VMAX"
        cleaned = re.sub(r"^Mega\s+", "", card_name)
        cleaned = re.sub(r"\s+(ex|EX|V|VMAX|VSTAR|GX)$", "", cleaned)
        return cleaned
    
    @classmethod
    def from_file(cls, file_path: Path, pack: Pack):
        text = file_path.stem.removesuffix(" Pokemon Card")
        middle = text.split(" ", 5)[5]
        
        # Sort longest to shortest so "Illustration Rare" is checked before "Rare"
        for r in sorted(rarity, key=len, reverse=True):
            if middle.endswith(f" {r}"):
                card_name = middle.removesuffix(f" {r}")
                return cls(card_name, r, pack, file_path)

        raise ValueError(f"Could not find rarity in: {file_path.name}")