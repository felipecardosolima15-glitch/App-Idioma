# =============================
#EASYENGLISH - VERSÃO COMPLETA
# =============================

# ---------- MÓDULO INICIANTE ----------

def modulo_numerais():
    print("\n📘 Módulo 1: Numerais")
    numerais = {
        1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five",
        6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten"
    }
    for num in range(1, 11):
        resposta = input(f"{num} -> ").strip().lower()
        if resposta == numerais[num].lower():
            print("✅ Correto!")
        else:
            print(f"❌ Errado! A resposta correta é '{numerais[num]}'.")

def modulo_cores():
    print("\n📘 Módulo 2: Cores")
    cores = {
        "Red": "vermelho", "Blue": "azul", "Yellow": "amarelo",
        "Black": "preto", "White": "branco", "Orange": "laranja",
        "Green": "verde", "Grey/Gray": "cinza", "Purple": "roxo"
    }
    for cor in cores:
        resposta = input(f"{cor} -> ").strip().lower()
        if resposta in [cores[cor], "gray"]:
            print("✅ Correto!")
        else:
            print(f"❌ Errado! A resposta correta é '{cores[cor]}'.")

def modulo_verbo_to_be():
    print("\n📘 Módulo 3: Verbo To Be")
    print("O verbo 'to be' significa 'ser' ou 'estar'. Formas básicas: I am | You are | He is | She is | It is | We are | They are\n")
    perguntas = [
        {"pergunta": "1️⃣ Escreva em inglês: Eu estou feliz.", "respostas_aceitas": ["i am happy", "i’m happy"]},
        {"pergunta": "2️⃣ Escreva em inglês: Ela é minha amiga.", "respostas_aceitas": ["she is my friend", "she’s my friend"]},
        {"pergunta": "3️⃣ Escreva em inglês: Nós somos estudantes.", "respostas_aceitas": ["we are students", "we’re students"]},
        {"pergunta": "4️⃣ Escreva em inglês: Eles estão cansados.", "respostas_aceitas": ["they are tired", "they’re tired"]},
        {"pergunta": "5️⃣ Escreva em inglês: Ele é um professor.", "respostas_aceitas": ["he is a teacher", "he’s a teacher"]},
        {"pergunta": "6️⃣ Escreva em inglês: Eu não estou com fome.", "respostas_aceitas": ["i am not hungry", "i’m not hungry"]}
    ]
    for q in perguntas:
        resposta = input(q["pergunta"] + "\n").strip().lower()
        if resposta in q["respostas_aceitas"]:
            print("✅ Correto!\n")
        else:
            print(f"❌ Errado! Respostas aceitas: {', '.join(q['respostas_aceitas'])}\n")

def menu_iniciante():
    while True:
        print("\n===== MÓDULO INICIANTE =====")
        print("1 - Numerais")
        print("2 - Cores")
        print("3 - Verbo To Be")
        print("0 - Voltar ao menu principal")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            modulo_numerais()
        elif escolha == "2":
            modulo_cores()
        elif escolha == "3":
            modulo_verbo_to_be()
        elif escolha == "0":
            break
        else:
            print("⚠️ Opção inválida! Tente novamente.")

# ---------- MÓDULO INTERMEDIÁRIO ----------

def modulo_simple_past():
    print("\n📗 Módulo 1: Simple Past")
    print("O Simple Past é usado para falar de ações concluídas no passado.\n")
    perguntas = [
        {"pergunta": "1- My family and I ___ to the beach last weekend, but it started to rain.",
         "resposta_correta": "My family and I went to the beach last weekend, but it started to rain."},
        {"pergunta": "2- A ___ you ____ the new episode last night?",
         "resposta_correta": "Did you watch the new episode last night?"},
        {"pergunta": "3- She ____ me because her phone was broken.",
         "resposta_correta": "She didn’t call me because her phone was broken."},
        {"pergunta": "4- The children _____ very quiet. What were they doing?",
         "resposta_correta": "The children were very quiet. What were they doing?"}
    ]
    for q in perguntas:
        resposta = input(q["pergunta"] + "\n# Escreva a frase completa:\n").strip()
        if resposta.lower() == q["resposta_correta"].lower():
            print("✅ Correto!\n")
        else:
            print(f"❌ Errado! A resposta correta é: {q['resposta_correta']}\n")

def modulo_past_continuous():
    print("\n📗 Módulo 2: Past Continuous")
    print("O Past Continuous é usado para descrever ações que estavam acontecendo em um momento específico do passado.\n")
    perguntas = [
        {"pergunta": "1- What _____ at 8 p.m last night? I called you, but you didn´t answer.",
         "resposta_correta": "What were you doing at 8 p.m last night? I called you, but you didn´t answer."},
        {"pergunta": "2- I ______ a shower when the doorbell ______.",
         "resposta_correta": "I was taking a shower when the doorbell rang."},
        {"pergunta": "3- They _____(not listen) to the music; they ____(talk) loudly",
         "resposta_correta": "They were not listening to the music; they were talking loudly."},
        {"pergunta": "4- While i______ for the bus it ______ to rain.",
         "resposta_correta": "While I was waiting for the bus it started to rain."}
    ]
    for q in perguntas:
        resposta = input(q["pergunta"] + "\n# Escreva a frase completa:\n").strip()
        if resposta.lower() == q["resposta_correta"].lower():
            print("✅ Correto!\n")
        else:
            print(f"❌ Errado! A resposta correta é: {q['resposta_correta']}\n")

def modulo_present_perfect_continuous():
    print("\n📗 Módulo 3: Present Perfect Continuous")
    print("O Present Perfect Continuous é usado para falar sobre ações que começaram no passado e continuam até o presente.\n")
    perguntas = [
        {"pergunta": "1- A: You look exhausted!\n   B: I am. I _____ for this exam for five hours straight.",
         "resposta_correta": "I have been studying for this exam for five hours straight."},
        {"pergunta": "2- How long ____(you/learn) English? Your accent is very good.",
         "resposta_correta": "How long have you been learning English?"},
        {"pergunta": "3- It ______ all day. I wish it would stop",
         "resposta_correta": "It has been raining all day. I wish it would stop."},
        {"pergunta": "4- He _____(not feel) well recently. He should see a doctor.",
         "resposta_correta": "He has not been feeling well recently. He should see a doctor."}
    ]
    for q in perguntas:
        resposta = input(q["pergunta"] + "\n# Escreva a frase completa:\n").strip()
        if resposta.lower() == q["resposta_correta"].lower():
            print("✅ Correto!\n")
        else:
            print(f"❌ Errado! A resposta correta é: {q['resposta_correta']}\n")

def menu_intermediario():
    while True:
        print("\n===== MÓDULO INTERMEDIÁRIO =====")
        print("1 - Simple Past")
        print("2 - Past Continuous")
        print("3 - Present Perfect Continuous")
        print("0 - Voltar ao menu principal")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            modulo_simple_past()
        elif escolha == "2":
            modulo_past_continuous()
        elif escolha == "3":
            modulo_present_perfect_continuous()
        elif escolha == "0":
            break
        else:
            print("⚠️ Opção inválida! Tente novamente.")

# ---------- MÓDULO FLUENTE (ESPAÇO RESERVADO) ----------

def menu_fluente():
    print("\n📘 Módulo Fluente em desenvolvimento...")
    print("Este módulo será adicionado futuramente com quizzes avançados, phrasal verbs e expressões idiomáticas.")

# ---------- MENU PRINCIPAL ----------

def menu_principal():
    while True:
        print("\n===== EASYENGLISH =====")
        print("1 - Módulo Iniciante")
        print("2 - Módulo Intermediário")
        print("3 - Módulo Fluente")
        print("0 - Sair do programa")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            menu_iniciante()
        elif escolha == "2":
            menu_intermediario()
        elif escolha == "3":
            menu_fluente()
        elif escolha == "0":
            print("Obrigado por usar o EasyEnglish! Até logo!")
            break
        else:
            print("⚠️ Opção inválida! Tente novamente.")

# ---------- EXECUÇÃO DO PROGRAMA ----------

if __name__ == "__main__":
    menu_principal()
