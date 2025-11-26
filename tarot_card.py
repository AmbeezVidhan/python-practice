import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random
import os

# More detailed card meanings
tarot_deck = {
    "The Fool": "Represents new beginnings, innocence, and a free spirit. It encourages taking a leap of faith.",
    "The Magician": "Symbolizes willpower, manifestation, and resourcefulness. You have all the tools you need.",
    "The High Priestess": "Intuition, divine feminine, and mystery. Trust your inner voice.",
    "Ace of Cups": "A new emotional beginning, love, or spiritual awakening.",
    "Two of Cups": "Harmony, mutual respect, and meaningful connection in a relationship.",
    "Three of Wands": "Expansion, foresight, and confidence in moving forward.",
    "King of Swords": "Intellectual authority, clarity, and truth. A wise and just leader.",
    "Ten of Pentacles": "Legacy, family, and long-term success in material matters.",
    # Add the rest or load from file/database for a complete deck
}

def draw_card():
    card = random.choice(list(tarot_deck.keys()))
    meaning = tarot_deck[card]
    card_name.set(card)
    card_meaning.set(meaning)
    
    # Load image
    image_path = f"images/{card}.jpg"
    if os.path.exists(image_path):
        img = Image.open(image_path)
        img = img.resize((200, 320), Image.ANTIALIAS)
        img = ImageTk.PhotoImage(img)
        card_image_label.config(image=img)
        card_image_label.image = img
    else:
        card_image_label.config(image='', text='[Image not found]', font=("Arial", 14))

# GUI setup
root = tk.Tk()
root.title("Tarot Card Reader")
root.geometry("400x600")

card_name = tk.StringVar()
card_meaning = tk.StringVar()

tk.Label(root, text="🔮 Tarot Card Reader", font=("Arial", 18, "bold")).pack(pady=10)

btn = tk.Button(root, text="Draw a Card", font=("Arial", 14), command=draw_card)
btn.pack(pady=10)

card_image_label = tk.Label(root)
card_image_label.pack(pady=10)

tk.Label(root, textvariable=card_name, font=("Arial", 16, "bold")).pack(pady=5)
tk.Label(root, textvariable=card_meaning, wraplength=360, justify="center", font=("Arial", 12)).pack(pady=10)

root.mainloop()
