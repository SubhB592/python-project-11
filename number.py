import random

DIFFICULTIES = {
    "1": ("Easy", 50, 10),
    "2": ("Medium", 100, 7),
    "3": ("Hard", 200, 8),
}

def choose_difficulty():
    print("\nChoose difficulty:")
    for key, (name, high, max_tries) in DIFFICULTIES.items():
        print(f"  {key}. {name} (1-{high}, {max_tries} attempts)")
    while True:
        choice = input("Your choice: ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Please enter 1, 2, or 3.")

def read_guess(high):
    while True:
        try:
            guess = int(input("\nEnter your guess: "))
        except ValueError:
            print("Please enter a valid whole number.")
            continue
        if not 1 <= guess <= high:
            print(f"Stay between 1 and {high}.")
            continue
        return guess

def play_round(high, max_tries):
    number = random.randint(1, high) #NOSONAR
    attempts = 0
    print(f"\nGuess a number between 1 and {high}. You have {max_tries} attempts.")

    while attempts < max_tries:
        guess = read_guess(high)
        attempts += 1

        if guess == number:
            print("\nCongratulations! You guessed correctly.")
            print("Total attempts:", attempts)
            return attempts
        elif guess < number:
            print("Too low! Try a higher number.")
        else:
            print("Too high! Try a lower number.")
        print(f"Attempts left: {max_tries - attempts}")

    print(f"\nOut of attempts! The number was {number}.")
    return None

def main():
    print("================================")
    print("       NUMBER GUESSING GAME")
    print("================================")

    best_scores = {}

    while True:
        name, high, max_tries = choose_difficulty()
        result = play_round(high, max_tries)

        if result is not None:
            best = best_scores.get(name)
            if best is None or result < best:
                best_scores[name] = result
                print(f"New best score on {name}: {result} attempts!")

        if best_scores:
            print("\nBest scores this session:")
            for level, score in best_scores.items():
                print(f"  {level}: {score} attempts")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGame ended. Thanks for playing!")
