tiv_dictionary = {

    "hello": "M sugh",

    "thank you": "M ngu",

    "water": "Mnger",

    "food": "Aôndo",

    "house": "Utyo",

    "school": "Ityo",

    "book": "Ishima",

    "friend": "Or",

    "mother": "Mama",

    "father": "Tata",

    "child": "Wan",

    "sun": "Ikyav",

    "moon": "Ikyav",

    "fire": "Aôndo",

    "earth": "Tar",

    "good": "Mdoo",

    "bad": "Msen",

    "come": "Va",

    "go": "Ya",

    "love": "Ishima"

}

print("Welcome to the English-Tiv Dictionary!")

word = input("Enter an English word: ").lower()

if word in tiv_dictionary:

    print("Tiv translation:", tiv_dictionary[word])

else:

    print("Sorry, word not found.")