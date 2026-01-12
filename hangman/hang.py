import getpass

# Stages of the hangman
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

# Step 1: Word/Phrase input by user (hidden)
secret_word = getpass.getpass("Player 1, enter the secret word/phrase (hidden): ").lower()

# Step 2: Setup game (keep spaces visible from the start)
guessed = [" " if ch == " " else "_" for ch in secret_word]
attempts = 0
max_attempts = len(hangman_stages) - 1
used_letters = set()

print("\n" * 50)  # clear screen effect
print("Welcome to Hangman!")
print(" ".join(guessed))

# Step 3: Game loop
while attempts < max_attempts and "_" in guessed:
    guess = input("Player 2, enter a letter: ").lower()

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

    print(hangman_stages[attempts])
    print(" ".join(guessed))
    print(f"Used letters: {', '.join(sorted(used_letters))}")

# Step 4: Result
if "_" not in guessed:
    print("🎉 Congratulations! You guessed the word/phrase:", secret_word)
else:
    print("💀 Game Over! The word/phrase was:", secret_word)