import json
import os

gastos = []

# Carrega os gastos salvos, se houver
def carregar_gastos():
    global gastos
    if os.path.exists("gastos.json"):
        with open("gastos.json", "r") as arquivo:
            gastos = json.load(arquivo)

# Salva os gastos no arquivo
def salvar_gastos():
    with open("gastos.json", "w") as arquivo:
        json.dump(gastos, arquivo, indent=4)

# Função para adicionar um gasto
def adicionar_gasto():
    descricao = input("Digite a descrição do gasto: ")
    valor = float(input("Digite o valor do gasto (ex: 25.90): "))
    categoria = input("Digite a categoria (ex: alimentação, lazer, etc): ")

    gasto = {
        "descricao": descricao,
        "valor": valor,
        "categoria": categoria
    }

    gastos.append(gasto)
    salvar_gastos()
    print("✅ Gasto adicionado com sucesso!\n")

# Função para mostrar os gastos
def mostrar_gastos():
    total = 0
    por_categoria = {}

    for gasto in gastos:
        total += gasto["valor"]
        cat = gasto["categoria"]
        por_categoria[cat] = por_categoria.get(cat, 0) + gasto["valor"]

    print(f"\n💰 Total de gastos: R$ {total:.2f}")
    print("📊 Gastos por categoria:")
    for cat, val in por_categoria.items():
        print(f" - {cat}: R$ {val:.2f}")
    print()

# Menu principal
def menu():
    carregar_gastos()
    while True:
        print("==== ORGANIZADOR DE GASTOS ====")
        print("1. Adicionar gasto")
        print("2. Ver resumo")
        print("3. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_gasto()
        elif opcao == "2":
            mostrar_gastos()
        elif opcao == "3":
            print("Encerrando... Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.\n")

# Inicia o programa
menu()
