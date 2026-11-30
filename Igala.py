
# IGALA LANGUAGE DICTIONARY
# English to Igala Translator

igala_dictionary = {
    "father": "Atah",
    "mother": "Iye",
    "house": "Unyi",
    "water": "Omi",
    "yam": "Uchu",
    "rice": "Ochikapa",
    "beans": "Egwa",
    "maize": "Akpa",
    "cassava": "Abacha",
    "orange": "Alemu",
    "banana": "Ogede",
    "nose": "Imọ",
    "ear": "Eti",
    "hand": "Ọwọ",
    "head": "Oji",
    "face": "Eju",
    "skin": "Añọ",
    "bone": "Achiku",
    "tongue": "Ukpalu",
    "knee": "Okuku",
    "one": "Oka",
    "two": "Eji",
    "three": "Ẹta",
    "four": "Ẹlẹ",
    "five": "Ẹlu"
}

print("================================")
print("     IGALA LANGUAGE DICTIONARY")
print("================================")

while True:
    print("\n1. Translate English to Igala")
    print("2. View all words")
    print("3. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        word = input("Enter English word: ").strip().casefold()

        if word in igala_dictionary:
            print("Igala translation:",
                  igala_dictionary[word])
        else:
            print("Sorry, word not found.")

    elif choice == "2":
        print("\nENGLISH       IGALA")
        print("----------------------")

        for english, igala in igala_dictionary.items():
            print(f"{english:<14} {igala}")

    elif choice == "3":
        print("Thank you for using Igala Dictionary!")
        break

    else:
        print("Invalid choice. Try again.")
