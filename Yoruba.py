"""
translator.py
COS Assignment: English to Yoruba Dictionary Translator
"""

# Dictionary containing 20 English words mapped to Yoruba translations using curly braces
yoruba_dict = {
    "come": "Wa",
    "go": "Lọ",
    "eat": "Jẹ",
    "water": "Omi",
    "friend": "Ọrẹ",
    "good": "Dara",
    "morning": "Owurọ",
    "night": "Alẹ",
    "money": "Owo",
    "house": "Ile",
    "food": "Ounjẹ",
    "book": "Iwe",
    "child": "Ọmọ",
    "mother": "Iya",
    "father": "Baba",
    "yes": "Bẹẹni",
    "no": "Rara",
    "please": "Jọọ",
    "thank you": "Ẹ ṣe",
    "welcome": "Ẹ ku abọ"
}

def main():
    print("=== English to Yoruba Translator ===")
    
    while True:
        print("\nAvailable English words in the library:")
        for word in yoruba_dict.keys():
            print(f"- {word}")
            
        user_word = input("\nEnter the English word you want to translate to Yoruba: ").strip().lower()
        
        if user_word in yoruba_dict:
            print(f"\n✨ Translation (Yoruba): **{yoruba_dict[user_word]}**")
        else:
            print(f"❌ Sorry, '{user_word}' is not in the dictionary.")
            
        # Loop control asking if the user wants to continue
        cont = input("\nWould you like to translate another word? (yes/no): ").strip().lower()
        if cont not in ['yes', 'y']:
            print("Exiting translator. Goodbye!")
            break

if __name__ == "__main__":
    main()
  
