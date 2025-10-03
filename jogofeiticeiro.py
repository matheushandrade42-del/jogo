import random

def jogo_magia():
    vida_jogador = 100
    vida_inimigo = 100

    while vida_jogador > 0 and vida_inimigo > 0:
        print(f"\nSua vida: {vida_jogador} | Vida do inimigo: {vida_inimigo}")
        print("\nEscolha a sua magia (1, 2 ou 3):")
        print("1 - Bola de fogo (Dano: 30, acerto 60%)")
        print("2 - Raio Congelante (Dano: 20, acerto 80%)")
        print("3 - Chuva de Meteoros (Dano: 50, acerto 30%)")
        
        try:
            feitico_jogador = int(input("Escolha seu ataque: "))
        except ValueError:
            feitico_jogador = 0  # inválido

        dano_jogador = 0
        chance_jogador = random.randint(1, 100)

        if feitico_jogador < 1 or feitico_jogador > 3:
            print("\nMagia inválida. Você perdeu o turno!\n")
        elif feitico_jogador == 1:
            print("\nBola de Fogo!")
            if chance_jogador <= 60:
                print("Você acertou! Deu 30 de dano.\n")
                dano_jogador = 30
            else:
                print("Seu feitiço falhou.\n")
        elif feitico_jogador == 2:
            print("\nRaio Congelante!")
            if chance_jogador <= 80:
                print("Você acertou! Deu 20 de dano.\n")
                dano_jogador = 20
            else:
                print("Seu feitiço falhou.\n")
        elif feitico_jogador == 3:
            print("\nChuva de Meteoros!")
            if chance_jogador <= 30:
                print("Você acertou! Deu 50 de dano.\n")
                dano_jogador = 50
            else:
                print("Seu feitiço falhou.\n")

        # Turno do inimigo
        feitico_inimigo = random.randint(1, 3)
        chance_inimigo = random.randint(1, 100)
        dano_inimigo = 0

        print("\nTURNO DO INIMIGO.")
        if feitico_inimigo == 1:
            print("Seu inimigo usou Bola de Fogo.")
            if chance_inimigo <= 60:
                print("A magia de seu inimigo foi efetiva.")
                dano_inimigo = 30
            else:
                print("A magia de seu inimigo falhou.")
        elif feitico_inimigo == 2:
            print("Seu inimigo usou Raio Congelante.")
            if chance_inimigo <= 80:
                print("A magia de seu inimigo foi efetiva.")
                dano_inimigo = 20
            else:
                print("A magia de seu inimigo falhou.")
        elif feitico_inimigo == 3:
            print("Seu inimigo usou Chuva de Meteoros.")
            if chance_inimigo <= 30:
                print("A magia de seu inimigo foi efetiva.")
                dano_inimigo = 50
            else:
                print("A magia de seu inimigo falhou.")

        # Aplica o dano
        vida_inimigo -= dano_jogador
        vida_jogador -= dano_inimigo

    # Resultado da batalha
    if vida_jogador > vida_inimigo:
        print("\nVocê emergiu vitorioso diante das adversidades. Parabéns!\n")
    else:
        print("\nVOCÊ PERDEU.\n")

# Iniciar o jogo
jogo_magia()
