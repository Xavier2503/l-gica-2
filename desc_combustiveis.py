# desc_combustiveis.py

litros = float(input("Digite a quantidade de litros: "))
tipo = input("Digite o tipo de combustível (A - Álcool / G - Gasolina): ").upper()

if tipo == "A":
    preco_litro = 2.89
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05

elif tipo == "G":
    preco_litro = 4.95
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06

else:
    print("Tipo de combustível inválido!")
    desconto = None

if desconto is not None:
    valor_sem_desconto = litros * preco_litro
    valor_desconto = valor_sem_desconto * desconto
    valor_final = valor_sem_desconto - valor_desconto

    print("**********")
    print(f"Litros: {litros:.2f}")
    print(f"Valor sem desconto: R$ {valor_sem_desconto:.2f}")
    print(f"Desconto aplicado: R$ {valor_desconto:.2f}")
    print(f"Valor a pagar: R$ {valor_final:.2f}")