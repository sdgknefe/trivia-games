import random

print("Welcome to Microbiology Trivia Game!!")
questions = {
    "What is the most distinctive feature of procaryotic cells?": "there is no nuclear membran",
    "what is the core component of bacteria cell walls?": "peptidoglycan",
    "Which group do the bacteria that appear purple in Gram staining belong to?": "gram-positive",
    "What do viruses need to reproduce?": "host cell",
    "Where does protein synthesis occur in bacteria?": "ribosome",
    "Which organisms are mostly affected from antibiotics?": "bacteria",
    "What are bacteria that live in an oxygen-rich environment called?": "aerobic" ,
    "What is the main compenent of fungal cell wall": "chitin",
    "What are bacteria that live in an oxygrn-free environment called?": "anaerobic",
    "What structure enables movement in bacteria?": "flagella",
    "What is the process of synthesizing RNA from DNA called?": "transcription",
    "What is the process of synthesizing proteins from RNA called?": "translation",
    "What is the resilient structure that bacteria from under hash condition": "endospore",
    "What is the term for the ability to cause disease?": "pathogenicity",
    "What staining technique is used to detect acid-fast bacteria": "ziehl-neelsen stain",
    "What enzyme allows bacteria to neutralize hyrogen peroxide?": "catalase",
    "What test diffirentiates Staphylacoccus aureus from other staphylacocci?": "coagulase",
    "What structure in gram-negaitve bacteria contributes to endotoxin activity?": "lipid a",
    "What is the name of the genetic transfer via bacteriophages?": "transduction",
    "What is the minimum inhibitory concentrantion of an antibiotic called?": "mic",
    "What is the primary target of fluroquinolone antibiotics?": "dna gyrase",
    "What is the name of the bacterial growth phase with maximum cell division?" : "log phase",
    "What type of immunity is provided by vaccination?": "active immunity",
    "Blood culture grows lactose fermenting gram-negative rods on MacConkey agar. What is the most likely genus?" : "escherichia",
    "Acid-Fast bacilli are seen in sputum sample. What disease is most likely?": "tuberculosis",
    "Growth on Mannitol Salt agar with yellow colonies suggest which organism?":"staphylacoccus aureus",
    "Beta-hemolysis is observed on blood agar. Which bacteria is commonly associated ?": "streptococcus pyogenes",
    "Encapsuled gram-negative rod causing urinary tract infections in hospitals is?": "klebsiella pneumoniae",
    "What does complete  cleaning around colonies on blood agar indicate?": "beta hemolysis",
}

def microbiology_trivia_game():
    question_list = list(questions.keys())
    total_question = 10
    score = 0
    selected_question = random.sample(question_list, total_question)

    for idx, question in enumerate(selected_question):
        print(f"{idx + 1}. {question}")
        user_answer=input("Your answer: ").lower().strip()
        correct_answer = questions[question]
   
        if user_answer == correct_answer:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer is {correct_answer}\n")
    
    print(f"Game over! Final score is: {score}/{total_question}")

microbiology_trivia_game()