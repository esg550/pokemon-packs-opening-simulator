import random
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

class Pack:
    def __init__(self, name: str):
        self.name = name
        self.cards = []  # This gets populated with all Card objects in the set

    def add_cards(self, cards: list):
        self.cards.extend(cards)

    def open(self, count: int = 10):
        # Pulls 'count' random Card instances from this pack's card pool
        return random.choices(self.cards, k=count)
    
    def open_pack(self, n_cards: int = 10):
        if not self.cards:
            print(f"No cards loaded in {self.name}!")
            return

        # 1. Pull actual Card instances instead of raw file paths
        pulled_cards = self.open(count=n_cards)

        # Create the figure once so the window stays put
        fig, ax = plt.subplots()

        # 2. Loop through the Card instances and use their attributes
        for i, card in enumerate(pulled_cards, start=1):
            ax.clear()
            ax.axis("off")
            
            img = mpimg.imread(card.image)
            ax.imshow(img)
            ax.set_title(f"Card {i}/{n_cards}: {card.pokemon} ({card.rarity})")
            
            plt.draw()
            # Waits for a mouse click or any key press (returns None if window is closed)
            if plt.waitforbuttonpress() is None:
                break

        plt.close(fig)


    def __str__(self):
        return self.name

