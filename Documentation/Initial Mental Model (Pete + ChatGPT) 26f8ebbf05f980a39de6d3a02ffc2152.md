# Initial Mental Model (Pete + ChatGPT)

**Link to conversation: https://chatgpt.com/share/68c7c30a-5014-8005-a452-dda60f60aa67**

### #1

The following items are the requisite items for the construction of dobble cards. How should I approach writing the program that constructs a set, containing sets of cards, where each card contains only one matching symbol with every other card (no two cards share more than one matching symbol)?

```python
items = [
"Anchor", "Apple", "Baby bottle", "Bomb", "Cactus", "Candle", "Taxi/car",
"Carrot", "Chess Piece/Knight", "Clock", "Clown", "Flower", "Dinosaur",
"Dolphin", "Dragon", "Exclamation mark", "Eye", "Fire", "Clover",
"Ghost", "Green splats", "Hammer", "Heart", "Ice cube", "Igloo", "Key",
"Ladybug", "Lightbulb", "Lightning bolt", "Lock", "Maple leaf",
"Moon", "No Entry sign", "Scarecrow", "Pencil", "Purple bird",
"Purple cat", "Purple dobble", "Lips", "Scissors",
"Skull and crossbones", "Snowflake", "Snowman", "Spider", "Spiderweb",
"Sun", "Sunglasses", "Target/crosshairs", "Tortoise", "Treble clef", "Tree",
"Water drip", "Dog", "Yin and Yang", "Zebra", "Question mark", "Cheese"
]

items.sort()

print(items)

items_dict = {i + 1: name for i, name in enumerate(items)}

items_reverse = {name: i + 1 for i, name in enumerate(items)}

print(f"Count: {len(items)}")
```

### #2

Goal is to turn this into a website for a digital Dobble game.

I want to start with a list of 57 emojis, which can be changed. Then, the cards are generated, each with a unique ID. First, I am given a random card. The website shows two cards: one is your most recent card won, and then the other is the next card in the deck. Each card shows the emojis/symbols. When I click on the two symbols that match, I "win" the card, and it moves from the right pile to the left pile. Then a counter shows how many cards I have gotten right.

If you click on two things that don't match there should be visual feedback.

When all cards are finished, and the pile is empty, show "game won", and display the average time to spot a symbol pair in the two cards, and also show the total time taken.

Then a restart game option should come up, and if a new high score is registered, then browser local storage should be updated to represent the new score.

Once you write the whole program, tell me how to get it set up and run it.