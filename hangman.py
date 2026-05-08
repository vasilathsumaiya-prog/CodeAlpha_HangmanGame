import random
words = ["apple", "tiger", "phone", "river", "chair"]
hints = {
    "apple": "A fruit",
    "tiger": "A wild animal",
    "phone": "Used for communication",
    "river": "Natural flowing water body",
    "chair": "Furniture used for sitting"
}
word = random.choice(words)
guessed_letters = []
display = ["_"] * len(word)
chances = 6
score = 0
print("WELCOME TO HANGMAN GAME")
print("------------------------")
print("Hint:", hints[word])
while chances > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print("Guessed Letters:", guessed_letters)
    print("Remaining Chances:", chances)
    print("Score:", score)
    guess = input("Enter a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one alphabet letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word:
        print("Correct Guess!")
        guessed_letters.append(guess)
        score += 10
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        print("Wrong Guess!")
        guessed_letters.append(guess)
        chances -= 1
        score -= 2
if "_" not in display:
    print("\nCongratulations! You Won!")
    print("The word is:", word)
else:
    print("\nGame Over!")
    print("The word was:", word)
print("Final Score:", score)