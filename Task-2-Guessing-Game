import random

while True:
    print("\n===== GUESSING GAME =====")
    print("I have selected a number between 1 and 100.")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess the number: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")

            elif guess > secret_number:
                print("Too High! Try again.")

            elif guess < secret_number:
                print("Too Low! Try again.")

            else:
                print("\nCongratulations! You guessed the correct number!")
                print("Secret Number:", secret_number)
                print("Total Attempts:", attempts)
                break

        except ValueError:
            print("Invalid input! Please enter a number.")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thank you for playing Guessing Game!")
        break
