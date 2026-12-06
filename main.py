import os

RECIPE = [
    "RENDANG SAPI PADANG — West Sumatra's beef, slow-braised in spiced coconut milk.",
    "Serves 4. Time: 3 hours. The beef turns spoon-tender as the sauce turns oily mahogany.",
    "Ingredients: 1 kg beef chuck in 5 cm cubes; 1 L coconut milk; 10 dried red chillies; 8 shallots; 5 garlic cloves; 3 cm ginger, galangal, turmeric; 2 stalks lemongrass; 3 daun salam; 4 kaffir lime leaves; 1 tsp coriander; 1/2 tsp cumin; 1 tbsp tamarind paste; 1 tbsp palm sugar; salt.",
    "Blend the chillies, shallots, garlic, ginger, galangal and turmeric into a smooth, brick-red paste.",
    "Simmer the paste in the coconut milk with the lemongrass, daun salam and lime leaves for 10 minutes, until the milk turns fragrant.",
    "Add the beef, coriander, cumin, tamarind and palm sugar; bring to a gentle boil.",
    "Cook uncovered on the lowest heat for 2 1/2 hours, stirring every 15 minutes, until the oil splits and the sauce clings dark and dry.",
    "Rest 15 minutes, then serve with steamed rice — the gravy should coat each cube, never pool.",
]


def main():
    text = "\n".join(RECIPE) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
