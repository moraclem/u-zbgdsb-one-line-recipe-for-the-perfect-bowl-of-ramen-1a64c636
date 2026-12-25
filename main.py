import os

ENTRY = (
    "Simmer 450ml pork-bone tonkotsu broth 25 min, season 2 tbsp shoyu tare, "
    "boil 120g thin noodles 90 sec, top torched chashu, 6-min jammy egg, "
    "menma, nori and scallions, swirl 1 tsp black garlic oil."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
