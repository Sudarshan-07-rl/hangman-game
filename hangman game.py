import random

# 1. Updated Scope: Predefined list of words with their descriptions
word_bank = [
    {"word": "python", "hint": "A popular high-level programming language named after a snake."},
    {"word": "coding", "hint": "The process of writing instructions for a computer to execute."},
    {"word": "program", "hint": "A set of instructions that a computer follows to perform a specific task."},
    {"word": "matrix", "hint": "A rectangular array of numbers, or a famous sci-fi movie simulation."},
    {"word": "genius", "hint": "An exceptionally intelligent or creative person."}
]

# Pick a random dictionary from the list
chosen_item = random.choice(word_bank)
secret_word = chosen_item["word"]
hint = chosen_item["hint"]

# Set up tracking variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6  # Limit incorrect guesses to 6

print("Welcome to Hangman!")
print(f"The word has {len(secret_word)} letters.")
# --- Display the description here ---
print(f"💡 Hint: {hint}") 

# 2. Key Concept: While loop for the main game state
while incorrect_guesses < max_attempts:
    # Display the current progress (e.g., p _ t h _ n)
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("\nWord: " + display_word.strip())
    print(f"Attempts remaining: {max_attempts - incorrect_guesses}")
    
    # Check if the player has uncovered all the letters
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word correctly!")
        break

    # 3. Basic console input
    guess = input("Guess a letter: ").lower().strip()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.")
        continue
    
    if guess in guessed_letters:
        print("You already guessed that letter. Try another one!")
        continue

    # Add the guess to our tracker
    guessed_letters.append(guess)

    # 4. Key Concept: If-else logic to check the guess
    if guess in secret_word:
        print(f"Good job! '{guess}' is in the word.")
    else:
        print(f"Sorry, '{guess}' is not in the word.")
        incorrect_guesses += 1

# If the loop finished because attempts ran out
if incorrect_guesses == max_attempts:
    print(f"\nGame Over! You ran out of attempts. The word was '{secret_word}'.")