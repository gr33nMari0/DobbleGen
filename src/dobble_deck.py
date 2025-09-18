# dobble_deck: the original symbol list for the dobble game

symbols = [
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

symbols.sort()

print(symbols)

symbols_dict = {i + 1: name for i, name in enumerate(symbols)}
symbols_reverse = {name: i + 1 for i, name in enumerate(symbols)}

print(f"Count: {len(symbols)}")

print(symbols_dict)

print(symbols_reverse)



# Want to create a deck of cards (set) where each card is a set of eight symbols.
deck = set()
card = set()