print('Caixa de Mercado')
print('-' * 40)
print('Desconto de 10% nos produtos acima de R$100!!') 

produtos_lista = []
    
while True:
    nome = input('Nome do produto: ')

    try:
        valor = float(input('Valor do produto: R$')) 

        if valor <= 0:
            print('Valor inválido.') 
            continue
        
        if valor >= 100:
            desconto = valor * 0.10
            valor_com_desconto = valor - desconto
        else:
            desconto = 0
            valor_com_desconto = valor

        produto = {
            'nome': nome,
            'valor': valor,
            'desconto': desconto,
            'valor_final': valor_com_desconto  
        }

        produtos_lista.append(produto)

    except ValueError:
        print('Valor inválido.')  

    continuar = input('Adicionar mais produtos? (s/n): ')
    
    if continuar.lower() == 'n':
        break

while True:
    print("\nProdutos atuais:")
    for i, p in enumerate(produtos_lista, start=1):
        print(f"{i} - {p['nome']}")

    remover = input("Deseja remover algum produto? (s/n): ")

    if remover.lower() == 'n':
        break

    try:
        indice = int(input("Digite o número do produto para remover: "))
        if 1 <= indice <= len(produtos_lista):
            removido = produtos_lista.pop(indice - 1)
            print(f"{removido['nome']} removido com sucesso.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite apenas números.")

print("\n" + "=" * 50)
print("                 CUPOM FISCAL")
print("=" * 50)

total_bruto = 0
total_desconto = 0

for i, p in enumerate(produtos_lista, start=1):
    print(f"{i}. {p['nome']:<15} R${p['valor']:>8.2f}")
    
    if p['desconto'] > 0:
        print(f"   Desconto:        -R${p['desconto']:>7.2f}")
    
    print(f"   Final:           R${p['valor_final']:>8.2f}")
    print("-" * 50)

    total_bruto += p['valor']
    total_desconto += p['desconto']

total_final = total_bruto - total_desconto

print(f"{'TOTAL BRUTO:':<20} R${total_bruto:>8.2f}")
print(f"{'TOTAL DESCONTO:':<20} -R${total_desconto:>7.2f}")
print(f"{'TOTAL FINAL:':<20} R${total_final:>8.2f}")
print("=" * 50) 