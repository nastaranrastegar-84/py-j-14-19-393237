


import data

def start_quiz():
    print("1. Geography  2. History")
    cat = input("Choose category: ")

    if cat == "1":
        questions = data.geo_questions
    elif cat == "2":
        questions = data.history_questions
    else:
        print("Invalid category.")
        return

    data.score = 0

    for q in questions:
        print(q[0])
        print(q[1])
        answer = input("Your answer: ")
        if answer == q[2]:
            print("Correct!")
            data.score = data.score + 1
        else:
            print("Wrong!")

    print("Your final score is:", data.score)