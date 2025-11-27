def calcular_media_e_situacao():
    """
    Função principal que realiza o cálculo e a verificação da situação.
    """
    print("\n--- Calculadora de Média Escolar ---")

    while True:
        try:
            
            nota1_str = input("Digite a primeira nota (ex: 7.5): ").replace(',', '.')
            nota2_str = input("Digite a segunda nota (ex: 8.0): ").replace(',', '.')

            nota1 = float(nota1_str)
            nota2 = float(nota2_str)

            
            if not (0 <= nota1 <= 10 and 0 <= nota2 <= 10):
                print("ATENÇÃO: As notas devem estar entre 0 e 10. Tente novamente.")
                continue 

            
            media = (nota1 + nota2) / 2

            
            if media >= 7.0:
                situacao = "APROVADO"
                mensagem = "Parabéns! Você alcançou a aprovação direta."
            elif media >= 5.0:
                situacao = "RECUPERAÇÃO"
                mensagem = "Sua média indica que você está de recuperação. Boa sorte!"
            else:
                situacao = "REPROVADO"
                mensagem = "Infelizmente, você foi reprovado."

            
            print("\n===================================")
            print(f"NOTAS REGISTRADAS: {nota1:.1f} e {nota2:.1f}")
            print(f"MÉDIA FINAL: {media:.2f}") 
            print(f"SITUAÇÃO: {situacao}")
            print(f"MENSAGEM: {mensagem}")
            print("===================================\n")

        except ValueError:
            
            print("\nERRO: Por favor, digite apenas números válidos para as notas.\n")
            continue 

        
        continuar = input("Deseja calcular a média de outro aluno? (s/n): ").strip().lower()
        if continuar != 's':
            print("\nObrigado por usar a calculadora de média. Até mais!")
            break 


if __name__ == "__main__":
    calcular_media_e_situacao()
