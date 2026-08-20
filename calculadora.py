print("=== CALCULADORA DE COMPRA ===")

produto = input("Digite o nome do produto: ")
preco = float(input("Digite o preço do produto: ")
quantidade = int(input("Digite a quantidade: "))

total = preco * quantidade

print()
print("Produto:", produto)
print("Quantidade:", quantidade)
print("Valor total: R$", total)