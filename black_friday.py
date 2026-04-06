# black_friday.py

print("********** BLACK FRIDAY **********")
print("1 - À vista (10% de desconto)")
print("2 - Cartão de débito (5% de desconto)")
print("3 - Cartão de crédito (3% de desconto)")
print("4 - PIX (7.5% de desconto)")
print("**********************************")

preco = float(input("Digite o valor total da venda: R$ "))
opcao = int(input("Escolha a forma de pagamento (1 a 4): "))

if opcao == 1:
    desconto = 0.10
elif opcao == 2:
    desconto = 0.05
elif opcao == 3:
    desconto = 0.03
elif opcao == 4:
    desconto = 0.075
else:
    print("Opção inválida!")
    desconto = None

if desconto is not None:
    valor_final = preco - (preco * desconto)
    print(f"Valor final com desconto: R$ {valor_final:.2f}")