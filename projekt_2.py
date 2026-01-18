"""

projekt_2.py: druhý projekt do Engeto Online Python Akademie


autor: Mikuláš Říha

email: riha239845@mot.sps-dopravni.cz

"""

import random

# 1. Generování tajného čísla
digits = list("0123456789")
while True:
    secret_digits = random.sample(digits, 4)
    if secret_digits[0] != "0":
        break
secret_number = "".join(secret_digits)

# 2. Úvodní texty
print("Hi there!")
print("-" * 47)
print("I've generated a random 4 digit number for you.")
print("Let's play a bulls and cows game.")
print("-" * 47)

attempts = 0

print("Enter a number:")
print("-" * 47)

# 3. Hlavní herní smyčka
while True:
    guess = input(">>> ")

    # Kontrola vstupu
    if not guess.isdigit():
        print("Error: Please enter only digits.")
        print("-" * 47)
        continue

    if len(guess) != 4:
        print("Error: The number must have exactly 4 digits.")
        print("-" * 47)
        continue

    if guess[0] == "0":
        print("Error: The number cannot start with zero.")
        print("-" * 47)
        continue

    if len(set(guess)) != 4:
        print("Error: All digits must be unique.")
        print("-" * 47)
        continue

    attempts += 1

    # 4. Kontrola výhry
    if guess == secret_number:
        print("Correct, you've guessed the right number")
        print(f"in {attempts} guesses!")
        print("-" * 47)

        # 5. Slovní hodnocení
        if attempts <= 12:
            rating = "amazing"
        elif attempts <= 52:
            rating = "average"
        else:
            rating = "not so good"

        print(f"That's {rating}!")
        break

    # 6. Výpočet Bulls a Cows
    bulls = 0
    cows = 0

    for i in range(4):
        if guess[i] == secret_number[i]:
            bulls += 1
        elif guess[i] in secret_number:
            cows += 1

    # 7. Výpis výsledku s ohledem na jednotné/množné číslo
    text_bulls = "bull" if bulls == 1 else "bulls"
    text_cows = "cow" if cows == 1 else "cows"

    print(f"{bulls} {text_bulls}, {cows} {text_cows}")
    print("-" * 47)
