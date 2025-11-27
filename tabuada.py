def gerar_fibonacci():
    """
    Função principal que solicita ao usuário o número de termos (N) e gera a sequência.
    """
    print("\n--- Gerador da Sequência de Fibonacci (Algoritmos e 'for') ---")
    print("A sequência começa com 0 e 1, e cada termo subsequente é a soma dos dois anteriores.")

    while True:
        try:
            
            n_str = input("Quantos termos da sequência de Fibonacci você deseja (N > 0)? ").strip()
            n_termos = int(n_str)

            if n_termos <= 0:
                print("Por favor, digite um número inteiro maior que zero.")
                continue

           
            termo_anterior = 0
            termo_atual = 1

            
            print("\n===================================")
            print(f"SEQUÊNCIA DE FIBONACCI com {n_termos} termos:")

           
            if n_termos == 1:
                print(termo_anterior)
           
            elif n_termos == 2:
                print(f"{termo_anterior}, {termo_atual}")
            
            else:
                
                print(f"{termo_anterior}, {termo_atual}", end="")

               
                for _ in range(2, n_termos):
                   
                    proximo_termo = termo_anterior + termo_atual

                    
                    print(f", {proximo_termo}", end="")

                   
                    termo_anterior = termo_atual
                    termo_atual = proximo_termo

               
                print()

            print("===================================\n")

        except ValueError:
            
            print("\nERRO: Por favor, digite um número inteiro válido (sem decimais).\n")
            continue

        
        continuar = input("Deseja gerar outra sequência de Fibonacci? (s/n): ").strip().lower()
        if continuar != 's':
            print("\nObrigado por usar o gerador de Fibonacci. Até mais!")
            break 


if __name__ == "__main__":
    gerar_fibonacci()