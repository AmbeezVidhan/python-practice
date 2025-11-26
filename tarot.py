import tkinter as tk
import random

# Tarot deck with detailed upright meanings
tarot_deck = {
    # Major Arcana
    "The Fool": "New beginnings, spontaneity, free spirit, potential.",
    "The Magician": "Manifestation, power, inspired action, resourcefulness.",
    "The High Priestess": "Intuition, unconscious knowledge, mystery.",
    "The Empress": "Fertility, abundance, nurturing, beauty.",
    "The Emperor": "Authority, structure, control, father figure.",
    "The Hierophant": "Tradition, spiritual wisdom, conformity.",
    "The Lovers": "Relationships, harmony, choices from the heart.",
    "The Chariot": "Willpower, determination, victory, control.",
    "Strength": "Courage, inner strength, patience, compassion.",
    "The Hermit": "Introspection, solitude, guidance, wisdom.",
    "Wheel of Fortune": "Cycles, fate, karma, turning points.",
    "Justice": "Truth, fairness, law, accountability.",
    "The Hanged Man": "Letting go, new perspective, pause.",
    "Death": "Endings, transformation, rebirth.",
    "Temperance": "Balance, healing, moderation, purpose.",
    "The Devil": "Temptation, addiction, materialism, restriction.",
    "The Tower": "Sudden change, upheaval, revelation.",
    "The Star": "Hope, inspiration, spiritual clarity.",
    "The Moon": "Illusion, intuition, confusion, dreams.",
    "The Sun": "Joy, success, positivity, vitality.",
    "Judgement": "Reflection, awakening, inner calling.",
    "The World": "Completion, achievement, celebration, wholeness.",

    # Minor Arcana - Cups
    "Ace of Cups": "New love, emotional awakening, spiritual connection.",
    "Two of Cups": "Partnership, attraction, mutual respect.",
    "Three of Cups": "Celebration, friendship, joy, community.",
    "Four of Cups": "Apathy, contemplation, reevaluation.",
    "Five of Cups": "Loss, grief, regret, emotional setbacks.",
    "Six of Cups": "Nostalgia, childhood, innocence, reunion.",
    "Seven of Cups": "Choices, imagination, illusions.",
    "Eight of Cups": "Withdrawal, searching for deeper meaning.",
    "Nine of Cups": "Contentment, emotional fulfillment, wishes coming true.",
    "Ten of Cups": "Happiness, family harmony, lasting joy.",
    "Page of Cups": "Creative opportunities, intuitive messages, new emotions.",
    "Knight of Cups": "Romantic proposals, idealism, charm.",
    "Queen of Cups": "Compassion, intuition, emotional stability.",
    "King of Cups": "Emotional balance, wisdom, diplomacy.",

    # Minor Arcana - Wands
    "Ace of Wands": "Inspiration, new opportunities, passion.",
    "Two of Wands": "Planning, decisions, future vision.",
    "Three of Wands": "Expansion, progress, foresight.",
    "Four of Wands": "Celebration, home, harmony, milestones.",
    "Five of Wands": "Conflict, competition, disagreements.",
    "Six of Wands": "Victory, success, public recognition.",
    "Seven of Wands": "Defending beliefs, standing ground.",
    "Eight of Wands": "Fast movement, progress, messages.",
    "Nine of Wands": "Persistence, resilience, last challenge.",
    "Ten of Wands": "Burden, stress, responsibility overload.",
    "Page of Wands": "Inspiration, discovery, enthusiasm.",
    "Knight of Wands": "Passion, impulsiveness, adventure.",
    "Queen of Wands": "Confidence, independence, determination.",
    "King of Wands": "Leadership, vision, boldness.",

    # Minor Arcana - Swords
    "Ace of Swords": "New ideas, clarity, breakthroughs.",
    "Two of Swords": "Indecision, stalemate, difficult choices.",
    "Three of Swords": "Heartbreak, betrayal, emotional pain.",
    "Four of Swords": "Rest, recovery, contemplation.",
    "Five of Swords": "Conflict, tension, betrayal, defeat.",
    "Six of Swords": "Transition, moving forward, leaving behind.",
    "Seven of Swords": "Deception, strategy, betrayal.",
    "Eight of Swords": "Restriction, fear, victim mindset.",
    "Nine of Swords": "Anxiety, nightmares, mental anguish.",
    "Ten of Swords": "Painful ending, loss, rock bottom.",
    "Page of Swords": "Curiosity, mental energy, truth-seeking.",
    "Knight of Swords": "Ambition, fast thinking, action.",
    "Queen of Swords": "Intelligence, fairness, clarity, independence.",
    "King of Swords": "Truth, authority, rational leadership.",

    # Minor Arcana - Pentacles
    "Ace of Pentacles": "New opportunities in career or finances.",
    "Two of Pentacles": "Balance, adaptability, juggling priorities.",
    "Three of Pentacles": "Teamwork, collaboration, skill building.",
    "Four of Pentacles": "Control, security, saving, possessiveness.",
    "Five of Pentacles": "Financial loss, hardship, isolation.",
    "Six of Pentacles": "Generosity, charity, balance in giving/receiving.",
    "Seven of Pentacles": "Long-term planning, investment, patience.",
    "Eight of Pentacles": "Skill development, hard work, mastery.",
    "Nine of Pentacles": "Luxury, self-sufficiency, financial independence.",
    "Ten of Pentacles": "Legacy, family wealth, success.",
    "Page of Pentacles": "Ambition, learning, new ventures.",
    "Knight of Pentacles": "Hard work, responsibility, routine.",
    "Queen of Pentacles": "Practicality, nurturing, financial care.",
    "King of Pentacles": "Stability, wealth, disciplined leadership."
}

# Function to draw a card
def draw_card():
    card = random.choice(list(tarot_deck.keys()))
    meaning = tarot_deck[card]
    card_name.set(f"🔮 You drew: {card}")
    card_meaning.set(f"📝 Meaning: {meaning}")

# GUI Setup
root = tk.Tk()
root.title("78-Card Tarot Reader")
root.geometry("500x400")
root.configure(bg="#f6f6f6")

card_name = tk.StringVar()
card_meaning = tk.StringVar()

tk.Label(root, text="🃏 Tarot Card Reader", font=("Helvetica", 20, "bold"), bg="#f6f6f6").pack(pady=20)

tk.Button(root, text="Draw a Card", font=("Helvetica", 14), command=draw_card).pack(pady=10)

tk.Label(root, textvariable=card_name, font=("Helvetica", 16, "bold"), wraplength=460, bg="#f6f6f6").pack(pady=10)
tk.Label(root, textvariable=card_meaning, wraplength=460, justify="center", font=("Helvetica", 12), bg="#f6f6f6").pack(pady=10)

root.mainloop()
