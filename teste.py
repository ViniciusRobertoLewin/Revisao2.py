#Aqui irei desenvolver meu código de teste afim de fazer uma revisão.

# Lista (array) global que armazenará os dicionários de cada motor
motores = []
proximo_id = 1


def cadastrar_motor():
    global proximo_id
    print("\n--- CADASTRAR NOVO MOTOR ---")
    modelo = input("Modelo / Fabricante: ").strip()
    potencia = input("Potência (ex: 5 CV, 100 HP): ").strip()
    tensao = input("Tensão (ex: 220V/380V): ").strip()
    rpm = input("Rotação (RPM): ").strip()

    motor = {
        "id": proximo_id,
        "modelo": modelo,
        "potencia": potencia,
        "tensao": tensao,
        "rpm": rpm,
    }

    motores.append(motor)
    proximo_id += 1
    print(f"Motor '{modelo}' cadastrado com sucesso! (ID: {motor['id']})")


def listar_motores():
    print("\n--- LISTA DE MOTORES CADASTRADOS ---")
    if not motores:
        print("Nenhum motor cadastrado no momento.")
        return

    for m in motores:
        print(
            f"ID: {m['id']} | Modelo: {m['modelo']} | Potência: {m['potencia']} | "
            f"Tensão: {m['tensao']} | RPM: {m['rpm']}"
        )


def buscar_motor():
    print("\n--- BUSCAR MOTOR ---")
    if not motores:
        print("Nenhum motor cadastrado.")
        return

    termo = input("Digite o ID ou parte do nome do modelo: ").strip().lower()
    encontrados = [
        m for m in motores if termo == str(m["id"]) or termo in m["modelo"].lower()
    ]

    if not encontrados:
        print("Nenhum motor encontrado com esse critério.")
    else:
        for m in encontrados:
            print(
                f"ID: {m['id']} | Modelo: {m['modelo']} | Potência: {m['potencia']} | "
                f"Tensão: {m['tensao']} | RPM: {m['rpm']}"
            )


def remover_motor():
    print("\n--- REMOVER MOTOR ---")
    if not motores:
        print("Nenhum motor cadastrado.")
        return

    try:
        id_remover = int(input("Digite o ID do motor que deseja remover: "))
    except ValueError:
        print("ID inválido. Digite apenas números.")
        return

    for i, m in enumerate(motores):
        if m["id"] == id_remover:
            removido = motores.pop(i)
            print(f"Motor '{removido['modelo']}' (ID: {id_remover}) removido com sucesso.")
            return

    print(f"Motor com ID {id_remover} não encontrado.")


def menu():
    while True:
        print("\n==============================")
        print("   SISTEMA DE MOTORES (TESTE) ")
        print("==============================")
        print("1. Cadastrar motor")
        print("2. Listar todos os motores")
        print("3. Buscar motor")
        print("4. Remover motor")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_motor()
        elif opcao == "2":
            listar_motores()
        elif opcao == "3":
            buscar_motor()
        elif opcao == "4":
            remover_motor()
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    menu()