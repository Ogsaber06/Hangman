import random

# Hangman drawing stages
hangman_stages = [
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """
]

# Function to load words from a file
def load_words(filename):
    try:
        with open(filename, "r") as f:
            return [line.strip().lower() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"⚠️ File '{filename}' not found.")
        return []

# Categories with file mapping
categories = {
    "movies": "movies.txt",
    "food": "food.txt",
    "sports": "sports.txt",
    "country": "countries.txt",
    "animals": "animals.txt"
}

print("Choose a category:")
for idx, cat in enumerate(categories.keys(), 1):
    print(f"{idx}. {cat.title()}")

choice = input("Enter your choice number: ").strip()

try:
    category = list(categories.keys())[int(choice) - 1]
except (ValueError, IndexError):
    print("❌ Invalid choice. Defaulting to Movies.")
    category = "movies"

# Load words from chosen category file
words = load_words(categories[category])

if not words:
    print("No words available in this category. Exiting.")
    exit()

# Pick a random secret word/phrase
secret_word = random.choice(words)

# Setup game (spaces visible)
guessed = [" " if ch == " " else "_" for ch in secret_word]
attempts = 0
max_attempts = len(hangman_stages) - 1
used_letters = set()
hint_given = False  # Track if hint was already revealed

print("\nWelcome to Hangman!")
print(f"Category: {category.title()}")
print(" ".join(guessed))

# Game loop
while attempts < max_attempts and "_" in guessed:
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single alphabet letter.")
        continue

    if guess in used_letters:
        print("You already guessed that letter.")
        continue

    used_letters.add(guess)

    if guess in secret_word:
        for i, letter in enumerate(secret_word):
            if letter == guess:
                guessed[i] = guess
        print("✅ Good guess!")
    else:
        attempts += 1
        print("❌ Wrong guess!")

        # Before last attempt, reveal a random hidden letter (only once)
        if attempts == max_attempts - 1 and not hint_given:
            hidden_indices = [i for i, ch in enumerate(secret_word) if guessed[i] == "_"]
            if len(hidden_indices) > 1:  # Only reveal if more than one letter left
                reveal_index = random.choice(hidden_indices)
                reveal_letter = secret_word[reveal_index]
                for i, ch in enumerate(secret_word):
                    if ch == reveal_letter:
                        guessed[i] = reveal_letter
                hint_given = True
                print(f"💡 Hint! Revealed all '{reveal_letter}' in the word!")


    print(hangman_stages[attempts])
    print(" ".join(guessed))
    print(f"Used letters: {', '.join(sorted(used_letters))}")

# Result
if "_" not in guessed:
    print(f"🎉 Congratulations! You guessed the {category} word/phrase: {secret_word}")
else:
    print(f"💀 Game Over! The {category} word/phrase was: {secret_word}")
