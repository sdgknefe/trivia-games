import random

questions={
    "Osmanli Devleti'nin kurucusu kimdir?": "osman gazi",
    "Türkiye'nin en uzun nehri hangisidir?": "kızılırmak",
    "Türkiye’nin en küçük ili hangisidir?": "yalova",
    "Cumhuriyet hangi tarihte ilan edilmiştir?": "29 ekim",
    "Penisilini kim keşfetmiştir?": "Fleming",
    "İnsan vücudundaki en büyük organ hangisidir?": "deri",
    "Fotosentez nerede gerçekleşir?": "kloroplast",
    "En küçük asal sayı nedir?": "2",
    "Türkiye’nin ilk yerli otomobili nedir?": "devrim",
    "GAP projesi hangi bölgede uygulanmaktadır?": "güneydoğu anadolu",
    "Reform hareketleri hangi ülkede başlamıştır?": "almanya",
    "Sanayi Devrimi ilk hangi ülkede başlamıştır?": "ingiltere",
    "İnsan vücudunda en büyük bez hangisidir?": "karaciğer",
    "Sinir hücresine ne ad verilir?": "nöron",
    "Türkiye’de petrol en çok hangi ilde çıkarılır?": "batman",
    "Newton’un birinci yasası nedir?": "eylemsizlik",
    "Bağışıklıkta antikor üreten hücre nedir?": "b lenfosit",
    "Rönesans ilk hangi ülkede başlamıştır?": "italya",
    "Türkiye’de sanayinin en gelişmiş olduğu bölge hangisidir?": "marmara",
    "Küresel ısınmanın temel nedeni nedir?": "karbon",
    "Yargı yetkisini kullanan kurum nedir?": "mahkemeler",
    "Enzimlerin genel yapısı nedir?": "protein",
    "Newton’un birinci yasası nedir?": "eylemsizlik",
    "Sanayi Devrimi ilk hangi ülkede başlamıştır?": "ingiltere",
    "Reform hareketlerinin öncüsü kimdir?": "martin luther",
    "Türkiye’de en fazla tarım çeşitliliği hangi bölgede görülür?": "akdeniz"
}

def general_trivia():
    question_list = list(questions.keys())
    total_question =10
    score=0
    selected_question =random.sample(question_list, total_question)

    for idx, question in enumerate (selected_question):
        print(f"{idx + 1}. {question}")
        user_answer = input("Cevap Veriniz: ").lower().strip()
        correct_answer = questions[question]

        if user_answer == correct_answer:
            print("Tebrikler Doğru Bildiniz!\n")
            score += 1
        else:
            print(f"Yanlış Cevap!\nDoğru Cevap: {correct_answer}\n")

    print("\n==========================\n")
    print(f"\nOyun sonu skorunuz: {score}/{total_question}\n")    
    print("\n==========================")

if __name__ == "__main__":
    general_trivia() 