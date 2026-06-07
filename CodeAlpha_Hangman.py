import random
words=["python","hangman","computer","mouse","keyboard"]
word=random.choice(words)
guesses_letter=[]
attempt=6
print("Welcome to Hangman Game")
while attempt>0:
    display_word=""
    for letter in word:
        display_word += letter + ""
    else:
        display_word += "_"
    print("\nword: ",display_word)
    if "_" not in display_word:
        print("Congratulation! you got the word: ", word)
        break
    guess = input("Enter a letter: ").lower()
    if guess in guesses_letter:
        print("You already guess that letter")
    elif guess in word:
        guesses_letter.append(guess)
        print("Correct")
    else:
        guesses_letter.append(guess)
        attempt -= 1
        print("Wrong! Attempt left: ",attempt)
if attempt == 0:
     print("\n Game over")
     print("The word was: ", word)
    
