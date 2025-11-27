

def verificar_par_ou_impar():
    """
    Função principal que solicita um número e verifica se ele é Par ou Ímpar.
    """
    print("\n--- Verificador de Número Par ou Ímpar ---")
    print("Vamos praticar a estrutura condicional e o operador MÓDULO (%).")

    while True:
        try:
           
            numero_str = input("Digite um número inteiro: ").strip()

            
            numero = int(numero_str)

            
            if numero % 2 == 0:
                resultado = "PAR"
                
                explicacao = f"{numero} dividido por 2 deixa resto 0."
            else:
                resultado = "ÍMPAR"
                explicacao = f"{numero} dividido por 2 deixa resto 1."

            
            print("\n===================================")
            print(f"NÚMERO DIGITADO: {numero}")
            print(f"RESULTADO: O número é {resultado}.")
            print(f"LÓGICA: {explicacao}")
            print("===================================\n")

        except ValueError:
            
            print("\nERRO: Por favor, digite um número inteiro válido (sem decimais).\n")
            continue 

        
        continuar = input("Deseja verificar outro número? (s/n): ").strip().lower()
        if continuar != 's':
            print("\nObrigado por usar o verificador de números. Até mais!")
            break 


if __name__ == "__main__":
    verificar_par_ou_impar()