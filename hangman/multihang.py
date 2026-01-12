import os
import random

# Folder where all text files are kept
DATA_DIR = "data"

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
    filepath = os.path.join(DATA_DIR, filename)
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return [line.strip().lower() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"⚠️ File '{filepath}' not found.")
        return []

# Categories with file mapping
categories = {
    "movies": "movies.txt",
    "food": "food.txt",
    "sports": "sports.txt",
    "country": "countries.txt",
    "animals": "animals.txt"
}

# Game for one player and one category
def play_hangman(player, category, words):
    secret_word = random.choice(words)
    guessed = [" " if ch == " " else "_" for ch in secret_word]
    attempts = 0
    max_attempts = len(hangman_stages) - 1
    used_letters = set()
    hint_given = False

    print(f"\n🎮 {player}'s turn! Category: {category.title()}")
    print(" ".join(guessed))

    while attempts < max_attempts and "_" in guessed:
        guess = input(f"{player}, enter a letter: ").lower()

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
            hidden_indices = [i for i, ch in enumerate(secret_word) if guessed[i] == "_"]
            if attempts == max_attempts - 1 and not hint_given and len(hidden_indices) > 1:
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

    # Scoring
    if "_" not in guessed:
        print(f"🎉 Congratulations {player}! You guessed: {secret_word}")
        return 10
    else:
        print(f"💀 Game Over {player}! The word was: {secret_word}")
        return -5

# Multiplayer setup
print("👥 Welcome to Multiplayer Hangman Tournament!")

num_players = int(input("Enter number of players: "))
players = []
scores = {}

for i in range(num_players):
    name = input(f"Enter player {i+1} name: ").strip()
    players.append(name)
    scores[name] = 0

# Play game
for category, filename in categories.items():
    words = load_words(filename)
    if not words:
        print(f"⚠️ Skipping {category} (no words in file).")
        continue

    for player in players:
        scores[player] += play_hangman(player, category, words)
        print(f"⭐ Current Score for {player}: {scores[player]}")
        print("-" * 40)

# Ranking
print("\n🏆 Final Ranking 🏆")

# Sort players by score
ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

# Track rank with ties
rank = 0
prev_score = None
display_rank = 0
for player, score in ranked:
    if score != prev_score:
        rank = display_rank + 1  # update rank only if score changes
    prev_score = score
    display_rank += 1

    # medals based on rank
    if rank == 1:
        medal = "🥇"
    elif rank == 2:
        medal = "🥈"
    elif rank == 3:
        medal = "🥉"
    else:
        medal = "🎯"

    print(f"{medal} Rank {rank} → {player}: {score} points")

# Find winners (highest score)
highest_score = ranked[0][1]
winners = [player for player, score in ranked if score == highest_score]

print("\n✨ Special Announcement ✨")
if len(winners) == 1:
    print(f"🏆 The Winner is: {winners[0]} with {highest_score} points! 🎉")
else:
    print(f"🤝 It's a tie! Winners are: {', '.join(winners)} with {highest_score} points each! 🏆✨")
