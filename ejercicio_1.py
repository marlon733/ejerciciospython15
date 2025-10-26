


def calcular_imc(peso, altura):
    return peso / (altura ** 2)
def imc(altura: float, peso: float) -> float:
    """Calcula y devuelve el peso y la ultura que se digite dando el imc."""
    return peso / (altura * altura)

def interpretar_imc(imc_val: float) -> str:
    """Devuelve la interpretación del imc."""
    if imc_val < 18.5:
        return "Bajo peso"
    elif imc_val < 25:
        return "Peso normal"
    elif imc_val < 30:
        return "Sobrepeso"
    else:

        return "Obesidad"

def main():


 while True:
    print("Bienvenido a la calculadora de IMC")
    altura = float(input("Digite su altura en metros : "))
    peso = float(input("Digite su peso en kilogramos: "))
    resultado = imc(altura, peso)
    print(f"Tu IMC es: {resultado:.2f} — {interpretar_imc(resultado)}")
    continuar = input("¿Deseas calcular otro IMC? (s/n): ").strip().lower()
    if continuar != "s":
        break


if __name__ == "__main__":
    main()
