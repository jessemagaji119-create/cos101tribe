
"""Translate a set of 20 English words into Hausa."""

# English words are the keys; Hausa translations are the values.
hausa_dictionary = {
    "hello": "sannu",
    "water": "ruwa",
    "food": "abinci",
    "house": "gida",
    "book": "littafi",
    "school": "makaranta",
    "sun": "rana",
    "moon": "wata",
    "tree": "itace",
    "child": "yaro",
    "mother": "uwa",
    "father": "uba",
    "friend": "aboki",
    "love": "kauna",
    "thank you": "na gode",
    "good morning": "ina kwana",
    "come": "zo",
    "go": "tafi",
    "we": "mu",
    "life": "rayuwa",
}


def main():
    language = input(
        "Choose a language to translate into (Hausa): "
    ).strip().lower()

    if language not in {"hausa", "hausawa"}:
        print(
            "Invalid language choice. Please run the program again "
            "and enter Hausa."
        )
        return

    print("\nEnglish → Hausa")
    for english_word, hausa_word in hausa_dictionary.items():
        print(f"{english_word}: {hausa_word}")


if __name__ == "__main__":
    main()
