import random

answers = []
guesses = []
outputs = []

while True:
    amswer = random.randint(1,2)

    guess = input ("Enter your guess as 1 for a head,2for a tail,or 0 to exit: ")

    if guess.isdigit():

        guess int(guess)

        if not (guess >=0 and guess <=2):
            print("Please enter 0,1,2.\n")
            break
        else:
            answers.append(answers)
            guesses.append(guess)

            if answers == guess:
                print("Correct\n")
                outputs.append(True)

            else:
                print("Wrong\n")
                outputs.append(False)
    else:
        print("Please enter 0, 1, or 2.")

    correct = [output for output in outputs if output]
    incorrect = [output for output in outputs if not output]

    print("Result")
    print("-------")
    print("You have made {} correct guess {}".format(len(correct),"es" if len(correct)> 1 else ""),end = "")
    print("and {} incorrect guess {}".format(len(correct),"es" if len(correct)> 1 else ""),end = "")

    for i in range(len(answers)):
        print("Round #{:d}".format(i+1))
        print("Answer: {:s}".format("Head" if answers[i] == 1 else "Tail"))
        print("Guess: {:s}".format("Head" if answers[i] == 1 else "Tail"))
        print("Result: {:s}".format("Correct" if outputs[i] else "Wrong"))
        print()