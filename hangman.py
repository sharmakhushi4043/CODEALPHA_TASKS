import random

# Predefined words with hints
words_with_hints = {
    "python": "A popular programming language known for simplicity.",
    "java": "A programming language often used for enterprise applications.",
    "swing": "A Java GUI toolkit for building desktop apps.",
    "mysql": "A widely used relational database system.",
    "module": "A reusable component or unit in programming."
}

# Hangman ASCII art stages
stages = [
    """
     ------
     |    |
          |
          |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
          |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
     |    |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|    |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
          |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    /     |
          |
    =========
    """,
    """
     ------
     |    |
     O    |
    /|\\   |
    / \\   |
          |
    =========
    """
]

# Randomly select a word and its hint
word, hint = random.choice(list(words_with_hints.items()))
guessed_letters = []
tries = 6
display_word = ["_"] * len(word)

print("=" * 50)
print("🎮 Welcome to Hangman Game 🎮")
print("=" * 50)
print("Hint:", hint)
print(stages[0])
print("Word: ", " ".join(display_word))
print("Remaining attempts:", tries)
print("=" * 50)

# Game loop
while tries > 0 and "_" in display_word:
    guess = input("👉 Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("✅ Good guess!")
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess
    else:
        tries -= 1
        print("❌ Wrong guess! Attempts left:", tries)

    print("=" * 50)
    print(stages[6 - tries])
    print("Word: ", " ".join(display_word))
    print("Used letters:", ", ".join(sorted(guessed_letters)))
    print("Remaining attempts:", tries)
    print("=" * 50)

# End of game
if "_" not in display_word:
    print("🎉 Congratulations! You guessed the word:", word)
else:
    print("💀 Game Over! The word was:", word)