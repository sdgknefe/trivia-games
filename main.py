
from micro_quiz.micro_quiz import microbiology_trivia_game
from general_quiz.general_quiz import general_trivia 
from genetic_quiz.genetic_quiz import genetic_trivia

games = {
   
    "1": ("Microbiology Quiz", microbiology_trivia_game),
    "2": ("General Knowledge Quiz", general_trivia),
    "3": ("Genetic Quiz", genetic_trivia)
  
    }

def menu():
    while True:
        print("================")
        print("\nTRIVIA GAME MENU\n")
        print("================")

        for key, (name, _) in games.items():
            print(f"{key}) {name}")

        print("4) Exit")

        choice = input("Select an option: ").strip()

        if choice == "4":
            print("Goodbye!")
            break

        elif choice in games :
            print("\n==========================")
            print(f"\nStarting {games[choice][0]}...\n")
            print("\n==========================")
            
            games[choice][1]()
        else:
            print("Invalid choice! Try Again")

if __name__ == "__main__":
    menu()


