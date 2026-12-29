import random
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

from pokemon_packs_opening_simulator.pack import Pack

def open_pack(pack: Pack, n_cards):
    file_path = Path('./data/delta-reign')
    jpg_files = [
        f for f in file_path.iterdir() 
        if f.is_file() and f.suffix.lower() in {".jpg", ".jpeg"}
    ]

    if not jpg_files:
        print("No JPG files found in the directory.")
        return

    random_cards = random.choices(jpg_files, k=n_cards)

    # Create the figure once so the window stays put
    fig, ax = plt.subplots()
    ax.axis("off")  # Hide pixel coordinate axes for a cleaner card look

    for i, card_path in enumerate(random_cards, start=1):
        ax.clear()
        ax.axis("off")
        
        img = mpimg.imread(card_path)
        ax.imshow(img)
        ax.set_title(f"Card {i}/{n_cards}: {card_path.stem}")
        
        plt.draw()
        # Waits for a mouse click or any key press (returns None if window is closed)
        if plt.waitforbuttonpress() is None:
            break

    plt.close(fig)
