
import random
import re


# NUMBER GUESSING GAME
def guessing_game():
    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100.")
    print("You have 10 attempts.")

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                score = max(0, 100 - (attempts - 1) * 10)

                print("\nCorrect! You won!")
                print("Attempts:", attempts)
                print("Your score:", score)
                return

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            else:
                print("Too high! Try a lower number.")

            print("Attempts remaining:", max_attempts - attempts)

        except ValueError:
            print("Invalid input! Enter a whole number.")

    print("\nGame over!")
    print("The correct number was:", secret_number)
    print("Your score: 0")


# WORD FREQUENCY ANALYZER
def word_counter():
    print("\n===== WORD FREQUENCY ANALYZER =====")

    filename = input("Enter text file name (example: sample.txt): ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        # Convert text into lowercase words
        words = re.findall(r"\b[a-zA-Z0-9']+\b", text.lower())

        if not words:
            print("The file is empty or contains no words.")
            return

        # Count word frequency
        word_count = {}

        for word in words:
            word_count[word] = word_count.get(word, 0) + 1

        # Sort by frequency (highest first)
        sorted_words = sorted(
            word_count.items(),
            key=lambda item: (-item[1], item[0])
        )

        print("\nTotal words:", len(words))
        print("Unique words:", len(word_count))
        print("\nMost Common Words:")

        for word, count in sorted_words[:10]:
            print(f"{word}: {count}")

    except FileNotFoundError:
        print("Error: File not found!")

    except PermissionError:
        print("Error: Permission denied!")

    except OSError as error:
        print("File error:", error)


# MAIN MENU
def main():
    while True:
        print("\n==============================")
        print("     PYTHON TOOLKIT")
        print("==============================")
        print("1. Number Guessing Game")
        print("2. Word Frequency Analyzer")
        print("3. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using Python Toolkit!")
            break

        else:
            print("Invalid choice! Select 1, 2 or 3.")


if __name__ == "__main__":
    main()
