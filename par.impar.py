
nome = input("Digite seu nome: ") 
mensagem = f"Olá, {nome}! Bem-vindo(a) ao Python."
print(mensagem) 



num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))


soma = num1 + num2


print(f"O resultado da soma de {num1} e {num2} é: {soma}")


nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))


media = (nota1 + nota2) / 2


status = "Aprovado" if media >= 7.0 else "Reprovado"


print(f"\nA Média das notas é: {media:.2f}")
print(f"O aluno está: {status}")
