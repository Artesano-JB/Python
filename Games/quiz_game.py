def new_game():
    guesses = []
    correct_guesses = 0
    question_num = 0
    for key in questions:
        print('---------------------')
        print(key)
        for i in options[question_num]:
            print(i)
        guess = input("Enter (A, B, C, or D): ").upper()
        guesses.append(guess)

        correct_guesses += check_answer(questions.get(key), guess)
        question_num += 1
    display_score(correct_guesses, guesses)


def check_answer(answer, guess):
    if answer == guess:
        print("Correct!")
        return 1
    else:
        print("Wrong!")
        return 0

def display_score(points, guesses):
    print('---------------------')
    print("Results")
    print('---------------------')
    print("Answers: ", end=' ')
    for i in questions:
        print(questions.get(i), end=' ')
    print()

    print("Guesses: ", end=' ')
    for i in guesses:
        print(i, end=' ')
    print()

    score = int((points/len(questions))*100)
    print("your score is:", str(score) + "%")


def play_again():

    response = input("Do you want to play again? (yes or no)").lower()
    if response == "yes" or response == "y":
        return True
    else:
        return False

questions = {
    "Who discovered America?" : "A",
    "What's the name of the biggest country in the world?" : "B",
    "What's the name of the number 1 tennis player in the world?" : "A",
    "What do you need to make yogurt?" : "C",
    "What is a mitochondria?" : "D"
    }
options = [["A. Cristobal Colon" , "B. Marco Polo", "C. Fernando de Magallanes", "D. James Cook"],
           ["A. Argentina", "B. Russia", "C. India", "D. Canada"],
           ["A. Jannik Sinner", "B. Novak Djokovic", "C. Rafael Nadal", "D. Roger Federer"],
           ["A. milk and fruits", "B. powder milk and sugar", "C. milk and yeast", "D. artificial milk"],
           ["A. a microbe", "B. a bacteria", "C. an animal cell", "D. the powerhouse of the cell"]]
new_game()

while play_again():
    new_game()

print("Quiz has ended. Thank you for playing!")