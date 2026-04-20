import random

print("==================================")
print("\nGenetik Bilgi Oyununa Hoşgeldiniz.\n")
print("==================================")

genetic_questiions= {
    "DNA'nın yapısal birimi nedir?": "Nükleotid",
    "RNA'da timin yerine hangi baz bulunur?": "Urasil",
    "DNA'dan RNA sentezine ne denir?": "Transkripsiyon",
    "RNA'dan protein sentezine ne denir?": "Translasyon",
    "Genetik yapıya ne denir?": "Genotip",
    "Gözlemlenebilir özellik nedir?": "Fenotip",
    "Baskın gen nedir?": "Dominant",
    "Çekinik gen nedir?": "Resesif",
    "Aynı genin alternatiflerine ne denir?": "Alel",
    "DNA'nın kendini kopyalamasına ne denir?": "Replikasyon",
    "Protein sentezinin gerçekleştiği organel nedir?": "Ribozom",
    "DNA'nın bulunduğu organel nedir?": "Çekirdek",
    "İnsanda kromozom sayısı kaçtır?": "46",
    "Gamette kromozom sayısı kaçtır?": "23",
    "Hücre bölünmesine ne denir?": "Mitoz",
    "Eşey hücresi oluşumuna ne denir?": "Mayoz",
    "Homozigot birey nedir?": "Saf",
    "Heterozigot birey nedir?": "Melez",
    "Mutasyon nedir?": "Değişim",
    "Kromozom anomalisi nedir?": "Anöploidi",
    "Down sendromu hangi kromozomla ilgilidir?": "21",
    "Genetik biliminin kurucusu kimdir?": "Mendel",
    "DNA modelini kim buldu?": "Watson-Crick",
    "RNA'nın açılımı nedir?": "Ribonükleik",
    "DNA'nın açılımı nedir?": "Deoksiribonükleik",
    "Gen nedir?": "DNA parçası",
    "Kodon nedir?": "Üçlü",
    "Antikodon nedir?": "tRNA üçlüsü",
    "Protein yapı taşına ne denir?": "Aminoasit",
    "mRNA'nın görevi nedir?": "Taşıma",
    "tRNA'nın görevi nedir?": "Taşıyıcı",
    "rRNA'nın görevi nedir?": "Yapısal",
    "Gen ifadesine ne denir?": "Ekspresyon",
    "DNA'nın sarmal yapısına ne denir?": "Çift sarmal",
    "Genetik çeşitliliğe ne denir?": "Varyasyon",
    "Kromozomun kopyalarına ne denir?": "Kromatid",
    "Sentromer nedir?": "Bağlantı",
    "DNA eşlenmesinde görev alan enzim nedir?": "Polimeraz",
    "Genetik şifreye ne denir?": "Kod",
    "Operon modeli hangi canlılarda görülür?": "Prokaryot"
}

# Play Game 

def genetic_trivia():
    question_list = list(genetic_questiions.keys())
    total_question = 5
    correct_count = 0
    puan= 0
    selected_question = random.sample(question_list, total_question)

    for idx, question in enumerate(selected_question):
        print(f"\n{idx +1}. {question}")
        user_answer = input("Cevap Veriniz: \n").lower().strip()
        correct_answer= genetic_questiions[question].lower().strip()
        
        if user_answer == correct_answer:
            print("===============================")
            print("\nTebrikler Doğru Cevap Verdiniz.\n")
            print("===============================")

            correct_count +=1
            puan += 10 
        else:
            print(f"\nYanlış Cevap.\nDoğru Cevap: {correct_answer} olacaktı!\n")
            print("======================================")
    print(f"\nToplam Doğru sayısı: {correct_count}/{total_question}\n")
    print(f"\nToplam Puan: {puan}")
    print("\n======================================\n")


# Entering and Run again 

def enter_game():
    start= input(f"\nOynamak ister misin? (E/H): ").lower().strip()

    if start != "e":
        
        print("\n=== Yine bekleriz! ===")

    else:
        while True:
            genetic_trivia()
            again= input("Tekrar Oynamak İster misin? (E/H): ").lower().strip()
            print("\n====================================")
            if again != "e":
                print("===================")
                print("Program Kapanıyor!!")
                break

enter_game()