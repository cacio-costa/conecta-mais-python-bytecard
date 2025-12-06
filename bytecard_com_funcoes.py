import os


def exibe_logo_bytecard():
    print("""
╭━━╮╱╱╱╱╭╮╱╱╱╭━━━╮╱╱╱╱╱╱╭╮
┃╭╮┃╱╱╱╭╯╰╮╱╱┃╭━╮┃╱╱╱╱╱╱┃┃
┃╰╯╰┳╮╱┣╮╭╋━━┫┃╱╰╋━━┳━┳━╯┃
┃╭━╮┃┃╱┃┃┃┃┃━┫┃╱╭┫╭╮┃╭┫╭╮┃
┃╰━╯┃╰━╯┃╰┫┃━┫╰━╯┃╭╮┃┃┃╰╯┃
╰━━━┻━╮╭┻━┻━━┻━━━┻╯╰┻╯╰━━╯
╱╱╱╱╭━╯┃
╱╱╱╱╰━━╯
""")


def carrega_compras_do_arquivo():
    try:
        with open('compras.txt', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha:
                    continue

                partes = linha.split(',')
                cartao, valor_str, data, cliente, categoria = partes
                valor = float(valor_str)
                
                compras.append({
                    'cartao': cartao,
                    'valor': valor,
                    'data': data,
                    'cliente': cliente,
                    'categoria': categoria
                })
    except FileNotFoundError:
        # Se der um erro de arquivo não encontrado, retorna uma lista vazia
        return []


def pede_opcao_do_usuario():
    print('# MENU #\n')
    print('1 - Cadastrar nova compra')
    print('2 - Listar compras')
    print('3 - Cancelar compra')
    print('4 - Calcular total gasto')
    print('5 - Gastos por categoria')
    print('6 - Salvar compras em arquivo')
    print('99 - Sair\n\n')

    opcao = int(input('Escolha uma opção: '))
    return opcao


def cadastra_compra(compras):
    cartao = input('Informe o cartão usado na compra: ')
    valor = float(input('Informe o valor da compra: R$ '))
    data = input('Informe a data da compra (DD/MM/AAAA): ')
    cliente = input('Informe o nome do cliente: ')
    categoria = input('Informe a categoria da compra: ')

    compras.append({
        'cartao': cartao,
        'valor': valor,
        'data': data,
        'cliente': cliente,
        'categoria': categoria
    })

    print(f'Compra de R$ {valor:.2f} cadastrada com sucesso!\n')


def lista_compras(compras):
    if len(compras) == 0:
        print('Nenhuma compra cadastrada!\n')
    else:
        print('Lista de compras cadastradas:')

        for compra in compras:
            print(f"Cartão: {compra['cartao']}, Valor: R$ {compra['valor']:.2f}, Data: {compra['data']}, Cliente: {compra['cliente']}, Categoria: {compra['categoria']}")

        print()


def cancela_compra(compras):
    if len(compras) == 0:
        print('Nenhuma compra cadastrada para cancelar!\n')
    else:
        cartao = input('Informe o cartão usado na compra: ')
        valor = float(input('Informe o valor da compra: R$ '))

        compra_encontrada = False
        for compra in compras:
            if compra['cartao'] == cartao and compra['valor'] == valor:
                compras.remove(compra)
                compra_encontrada = True

                print(f'Compra de R$ {valor:.2f} cancelada no cartão {cartao}!\n')
                break
        
        if not compra_encontrada:
            print(f'Compra de valor R$ {valor:.2f} no cartão {cartao} não localizada.\n')


def calcula_total_gasto(compras):
    if len(compras) == 0:
        print('Nenhuma compra cadastrada para calcular o total gasto!\n')
    else:
        cartao = input('Informe o cartão para calcular o total gasto: ')

        total = 0
        for compra in compras:
            if compra['cartao'] == cartao:
                total += compra['valor']
        
        if total == 0:
            print(f'Cartão {cartao} não efetuou nenhuma compra\n')
        else:
            print(f'Total gasto: R$ {total:.2f}\n')


def calcula_gastos_por_categoria(compras):
    if len(compras) == 0:
        print('Nenhuma compra cadastrada para calcular gastos por categoria!\n')
    else:
        cartao = input('Informe o cartão para calcular gastos por categoria: ')

        total_por_categoria = {}
        for compra in compras:
            if compra['cartao'] == cartao:
                categoria = compra['categoria']

                if categoria not in total_por_categoria:
                    total_por_categoria[categoria] = 0

                total_por_categoria[categoria] += compra['valor']

        if len(total_por_categoria) == 0:
            print(f'Cartão {cartao} não efetuou nenhuma compra\n')
        else:
            for categoria, total in total_por_categoria.items():
                print(f'{categoria}: R$ {total:.2f}')
                
            print()


def salva_compras_em_arquivo(compras):
    if len(compras) == 0:
        print('Nenhuma compra cadastrada para salvar em arquivo!\n')
    else:
        with open('compras.txt', 'w') as arquivo:
            for compra in compras:
                linha = f"{compra['cartao']},{compra['valor']},{compra['data']},{compra['cliente']},{compra['categoria']}\n"
                arquivo.write(linha)

        print(f'Compras salvas com sucesso no arquivo compras.txt!\n')



########################
## INÍCIO DO PROGRAMA ##
########################
exibe_logo_bytecard()

# carrega as compras do arquivo ao iniciar o programa
compras = carrega_compras_do_arquivo()
opcao_escolhida = pede_opcao_do_usuario()

while opcao_escolhida != 99:
    os.system('clear' if os.name == 'posix' else 'cls')

    print(f'Opção {opcao_escolhida} escolhida...\n')
    
    if opcao_escolhida == 1:
        cadastra_compra(compras)
    elif opcao_escolhida == 2:
        lista_compras(compras)
    elif opcao_escolhida == 3:
        cancela_compra(compras)
    elif opcao_escolhida == 4:
        calcula_total_gasto(compras)
    elif opcao_escolhida == 5:
        calcula_gastos_por_categoria(compras)
    elif opcao_escolhida == 6:
        salva_compras_em_arquivo(compras)
    else:
        print('Opção inválida!\n')

    input('Pressione Enter para continuar...')
    opcao_escolhida = pede_opcao_do_usuario()

#####################
## FIM DO PROGRAMA ##
#####################
print('ByteCard encerrado!')