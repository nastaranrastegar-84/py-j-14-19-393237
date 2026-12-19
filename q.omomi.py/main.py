



from quiz_func import start_quiz
from score_func import view_score
from rank_func import show_rank

def main():
    while True:
        menu = input("1. Start Quiz  2. View Score  3. Show Rank  4. Exit: ")

        match menu:
            case "1":
                start_quiz()
            case "2":
                view_score()
            case "3":
                show_rank()
            case "4":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice.")

