
def cadastrar_cliente(nome, dispositivo):
    cliente = {
        'nome': nome,
        'dispositivo': dispositivo
    }
    return cliente


def procurar_cliente(clientes, nome):
    for cliente in clientes:
        if cliente['nome'] == nome:
            return cliente

    return None


def salvar_dados(clientes):
    with open('clientes.txt', 'w', encoding='utf-8') as arquivo:
        for cliente in clientes:
            arquivo.write(
                f"{cliente['nome']};{cliente['dispositivo']}\n"
            )


def carregar_dados():
    clientes = []

    try:
        with open('clientes.txt', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                nome, dispositivo = linha.strip().split(';')

                cliente = cadastrar_cliente(nome, dispositivo)
                clientes.append(cliente)

    except FileNotFoundError:
        pass

    return clientes


clientes = carregar_dados()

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

            cliente = cadastrar_cliente(nome, dispositivo)
            clientes.append(cliente)

            salvar_dados(clientes)

            print(f'{nome} cadastrado!!')

        case 2:
            print('Clientes esperando:')

            for cliente in clientes:
                print(cliente['nome'], cliente['dispositivo'])

        case 3:
            nome = input('Nome do cliente: ').capitalize().strip()

            cliente_encontrado = procurar_cliente(clientes, nome)

            if cliente_encontrado:
                print(cliente_encontrado['nome'])
                print(cliente_encontrado['dispositivo'])
            else:
                print('Cliente não encontrado')

        case 4:
            nome = input('Qual cliente desistiu? ').capitalize().strip()

            cliente_encontrado = procurar_cliente(clientes, nome)

            if cliente_encontrado:
                clientes.remove(cliente_encontrado)
                salvar_dados(clientes)
                print('Cliente removido com sucesso!')
            else:
                print('Cliente não encontrado')

        case 0:
            print('Até a próxima!!')
            break
