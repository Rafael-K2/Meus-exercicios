
def cadastrar_cliente(nome, dispositivo, contador_id):
    cliente = {
        'ID': contador_id,
        'nome': nome,
        'dispositivo': dispositivo
    }
    contador_id += 1
    return cliente, contador_id

def procurar_cliente(clientes, nome):
    for cliente in clientes:
        if cliente['nome'] == nome:
            return cliente

    return None

def salvar_dados(clientes):
    with open('clientes.txt', 'w', encoding='utf-8') as arquivo:
        for cliente in clientes:
            arquivo.write(
                f"{cliente['ID']};{cliente['nome']};{cliente['dispositivo']}\n"
            )

def carregar_dados():
    clientes = []
    contador_id = 1
    try:
        with open('clientes.txt', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                if not linha.strip():
                    continue
                id_cliente, nome, dispositivo = linha.strip().split(';')
                id_cliente = int(id_cliente)
                cliente = {
                    'ID': id_cliente,
                    'nome': nome,
                    'dispositivo': dispositivo
                }
                clientes.append(cliente)
                if id_cliente >= contador_id:
                    contador_id = id_cliente + 1
    except FileNotFoundError:
        pass

    return clientes, contador_id

contador_id = 1
clientes, contador_id = carregar_dados()

while True:
    print('''
Bem vindo ao sistema de assistência técnica

[1] Cadastro de cliente
[2] Clientes pendentes
[3] Pesquisar cliente
[4] Cliente desistiu
[0] Sair
    ''')
    try:
        escolha = int(input('Sua escolha: '))
    except ValueError:
        print('Coloque apenas números!!')
        continue
    match escolha:
        case 1:
            nome = input('Nome do cliente: ').capitalize().strip()
            dispositivo = input('Dispositivo: ').capitalize().strip()
            cliente, contador_id = cadastrar_cliente(
                nome, dispositivo, contador_id
            )
            clientes.append(cliente)
            salvar_dados(clientes)
            print(f'{nome} cadastrado!! ID: {cliente["ID"]}')
        case 2:
            print('Clientes esperando:')
            for cliente in clientes:
                print(
                    f"ID: {cliente['ID']} | "
                    f"Nome: {cliente['nome']} | "
                    f"Dispositivo: {cliente['dispositivo']}"
                )
        case 3:
            try:
                id_cliente = int(input('ID do cliente: '))
            except ValueError:
                print('Digite um ID numérico!')
                continue
            cliente_encontrado = None
            for cliente in clientes:
                if cliente['ID'] == id_cliente:
                    cliente_encontrado = cliente
                    break
            if cliente_encontrado:
                print(cliente_encontrado['nome'])
                print(cliente_encontrado['dispositivo'])
            else:
                print('Cliente não encontrado')
        case 4:
            try:
                id_cliente = int(input('Qual ID do cliente desistiu? '))
            except ValueError:
                print('Digite um ID numérico!')
                continue
            cliente_encontrado = None
            for cliente in clientes:
                if cliente['ID'] == id_cliente:
                    cliente_encontrado = cliente
                    break
            if cliente_encontrado:
                clientes.remove(cliente_encontrado)
                salvar_dados(clientes)
                print('Cliente removido com sucesso!')
            else:
                print('Cliente não encontrado')
        case 0:
            print('Até a próxima!!')
            break
        case _:
            print('Opção inválida!')
