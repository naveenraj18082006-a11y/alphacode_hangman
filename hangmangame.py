import random

# Word list with hints
word_list = {
    "apple": "Fruit",
    "banana": "Fruit",
    "mango": "Fruit",
    "python": "Programming Language",
    "computer": "Electronic Device",
    "keyboard": "Computer Accessory",
    "football": "Sport",
    "elephant": "Animal"
}

hangman = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]

while True:
    word = random.choice(list(word_list.keys()))
    hint = word_list[word]

    guessed = []
    attempts = 6

    print("\n====== HANGMAN GAME ======")
    name = input("Enter your name: ")
    print(f"Welcome {name}!")
    print("Hint:", hint)

    while attempts > 0:

        print(hangman[6 - attempts])

        display = ""

        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)

        if "_" not in display:
            print("\n🎉 Congratulations!", name)
            print("You guessed the word:", word)
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one alphabet!")
            continue

        if guess in guessed:
            print("Already guessed!")
            continue

        guessed.append(guess)

        if guess in word:
            print("✅ Correct!")
        else:
            attempts -= 1
            print("❌ Wrong!")
            print("Attempts left:", attempts)

    if attempts == 0:
        print(hangman[6])
        print("\n💀 Game Over!")
        print("Correct word was:", word)

    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("Thanks for playing! ❤️")
        break