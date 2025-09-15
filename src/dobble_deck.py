# dobble_deck: the original symbol list for the dobble game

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

