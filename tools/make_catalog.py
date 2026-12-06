import csv
import random

random.seed(42)

cats = {
    "outdoor": ["Backpack", "Tent", "Lantern", "Bottle", "Jacket", "Boots", "Sleeping Bag", "Stove"],
    "tech": ["Mouse", "Keyboard", "USB-C Hub", "Monitor Arm", "Webcam", "Headset", "Charger", "SSD"],
    "home": ["Mug", "Lamp", "Throw", "Pillow", "Vase", "Clock", "Rug", "Kettle"],
    "office": ["Notebook", "Pen Set", "Desk Mat", "Organizer", "Stapler", "Planner", "Binder", "Chair"],
    "kitchen": ["Pan", "Knife", "Cutting Board", "Blender", "Spatula", "Pot", "Grater", "Scale"],
}
brands = ["Northpeak", "Volt", "Hearth", "Paperly", "Kitchenly", "Ardent", "Lumo", "Brookside", "Orbit", "Kestrel"]
adj = ["compact", "premium", "lightweight", "durable", "classic", "ergonomic", "eco", "smart", "foldable", "insulated", "wireless", "modular"]
mat = ["steel", "bamboo", "cotton", "aluminium", "ceramic", "recycled plastic", "oak", "glass", "leather", "nylon"]

with open("data/products.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "sku", "name", "category", "brand", "price", "stock", "description"])
    for i in range(1, 60001):
        c = random.choice(list(cats))
        n = random.choice(cats[c])
        b = random.choice(brands)
        a1, a2 = random.sample(adj, 2)
        m = random.choice(mat)
        name = f"{b} {a1.title()} {n} {random.randint(100, 999)}"
        desc = f"{a1} {a2} {n.lower()} made of {m}, part of the {b} {c} range. Model {i}."
        writer.writerow([i, f"{c[:3].upper()}-{i:06d}", name, c, b, round(random.uniform(3, 400), 2), random.randint(0, 500), desc])
