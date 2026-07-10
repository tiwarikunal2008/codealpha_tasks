import random

words = ["python", "hangman", "keyboard", "science", "computer"]

def choose_word():
    return random.choice(words)

def display_progress(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def play_game():
    word = choose_word()
    guessed_letters = []
    attempts_left = 6

    print("Welcome to Hangman!")
    print("You have 6 incorrect guesses allowed.\n")

    while attempts_left > 0:
        print(display_progress(word, guessed_letters))
        print("Attempts left:", attempts_left)

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            attempts_left -= 1
            print("Wrong guess!\n")
        else:
            print("Good guess!\n")

        if all(letter in guessed_letters for letter in word):
            print("You guessed the word:", word)
            print("You win!")
            return

    print("You ran out of attempts.")
    print("The word was:", word)
    print("Better luck next time!")

if __name__ == "__main__":
    play_game()