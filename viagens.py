# viagens.py

distancia = float(input("Digite a distância da viagem em Km: "))

if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45

print("**********")
print(f"Distância: {distancia:.0f} Km")
print(f"Preço da passagem: R$ {preco:.2f}")