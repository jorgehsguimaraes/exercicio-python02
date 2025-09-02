# solicita a idade do cliente
nome = input("Digite seu nome: ")
print(f"Bem vindo ao cinema da cidade sr(a). {nome}")
idade = int(input("Por favor, digite sua idade: "))

# preços dos ingressos
filmes = {
    "1": {"nome": "FILME INFANTIL", "preco": 12.00},
    "2": {"nome": "FILME ADOLESCENTE", "preco": 16.50},
    "3": {"nome": "FILME EMOCIONANTE", "preco": 24.00}
}

# combos com preços 
combos = {
    "1": {"nome": "Pipoca + Refrigerante", "preco": 20.00},
    "2": {"nome": "Hambúrguer + Batata frita + Refrigerante", "preco": 35.00},
    "3": {"nome": "Balde de Pipoca doce e salgada + Refrigerante", "preco": 30.00}
}

# sugestão de filme pelo sistema
if idade < 12:
    recomendado = "1"
elif idade < 18:
    recomendado = "2"
else:
    recomendado = "3"

print(f"Recomendamos o {filmes[recomendado]['nome']}.")

# quantidade de ingressos
ingressos = int(input("Quantos ingressos você deseja comprar? "))

# total inicial (só ingressos do recomendado, caso escolha sim)
total = 0
filme_escolhido = input("Deseja escolher o filme recomendado? (sim/não) ").strip().lower()

if filme_escolhido == "sim":
    filme = recomendado
else:
    print("Escolha o filme: ")
    for k, v in filmes.items():
        print(f"{k} - {v['nome']} (R$ {v['preco']:.2f})")
    filme = input("Digite o número do filme: ")

if filme in filmes:
    preco_ingressos = filmes[filme]['preco'] * ingressos
    total += preco_ingressos
    print(f"Você escolheu {filmes[filme]['nome']} - Total ingressos: R$ {preco_ingressos:.2f}")
else:
    print("Filme inválido!")
    exit()

# escolha de combos
print("\nTemos os seguintes combos disponíveis:")
for k, v in combos.items():
    print(f"{k} - {v['nome']} (R$ {v['preco']:.2f})")

combo = input("Deseja escolher algum combo? (digite o número ou 'não') ").strip().lower()

if combo in combos:
    qtd_combo = int(input(f"Quantos do {combos[combo]['nome']} você deseja? "))
    preco_combos = combos[combo]['preco'] * qtd_combo
    total += preco_combos
    print(f"Você adicionou {qtd_combo}x {combos[combo]['nome']} - Total combos: R$ {preco_combos:.2f}")
else:
    print("Nenhum combo selecionado.")

# valor final
print("\n===== RESUMO DO PEDIDO =====")
print(f"Ingressos ({ingressos}x {filmes[filme]['nome']}): R$ {preco_ingressos:.2f}")
if combo in combos:
    print(f"Combos ({qtd_combo}x {combos[combo]['nome']}): R$ {preco_combos:.2f}")
print(f"TOTAL A PAGAR: R$ {total:.2f}")