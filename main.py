def calcularBmr(peso, altura, idade):
    bmr = (10 * peso) + (6.25 * altura) - (5 * idade) + 5
    print(f"Taxa metabólica basal: {bmr:.1f}")

if __name__ == "__main__":
    peso = int(input("Insira seu peso: "))
    altura = float(input("Insira sua altura: "))
    idade = int(input("insira sua idade: "))

    calcularBmr(peso, altura, idade)