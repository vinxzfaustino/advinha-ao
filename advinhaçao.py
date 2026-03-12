numero = 7
tentativa = 0

print("JOGO DE ADIVINHAÇÃO")
print("Tente adivinhar o número de 1 a 10")

while tentativa != numero:
    tentativa = int(input("Digite um número: "))

    if tentativa < numero:
        print("O numero é maior que isso")
    
    if tentativa > numero:
        print("Muito alto!")

print("Parabéns! Você acertou o número!")
