import os
from modelos import Cartao

cartoes = []


compras = []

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

print('# MENU #\n')
print('1 - Cadastrar nova compra')
print('2 - Listar compras')
print('3 - Cadastrar novo cartão')
print('4 - Listar cartões')
print('5 - Alterar dados do cartão')
print('99 - Sair\n\n')

opcao_escolhida = int(input('Escolha uma opção: '))

while opcao_escolhida != 99:
    os.system('clear' if os.name == 'posix' else 'cls')

    print(f'Opção {opcao_escolhida} escolhida...\n')
    
    if opcao_escolhida == 1:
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
    elif opcao_escolhida == 2:
        if len(compras) == 0:
            print('Nenhuma compra cadastrada!\n')
        else:
            print('Lista de compras cadastradas:')
            for compra in compras:
                print(f"Cartão: {compra['cartao']}, Valor: R$ {compra['valor']:.2f}, Data: {compra['data']}, Cliente: {compra['cliente']}, Categoria: {compra['categoria']}")
            print()
    elif opcao_escolhida == 3:
        numero = input('Informe o número do cartão: ')
        titular = input('Informe o nome do titular do cartão: ')

        novo_cartao = Cartao(numero, titular)
        cartoes.append(novo_cartao)

        print(f'Cartão {numero} cadastrado com sucesso!\n')
    elif opcao_escolhida == 4:
        if len(cartoes) == 0:
            print('Nenhum cartão cadastrado!\n')
        else:
            print('Cartões cadastrados:')

            for cartao in cartoes:
                print(f'Número: {cartao._numero}, Titular: {cartao._titular}')
            
            print()
    elif opcao_escolhida == 5:
        numero = input('Informe o número do cartão a ser alterado: ')
        encontrado = False

        for cartao in cartoes:
            if numero == cartao._numero:
                encontrado = True

                novo_numero = input('Informe o novo número (deixe em branco para manter o atual): ')
                if novo_numero != '':
                    cartao._numero = novo_numero
    
                novo_titular = input('Informe o novo titular (deixe em branco para manter o atual): ')
                if novo_titular != '':
                    cartao._titular = novo_titular

                print('Dados do cartão alterados com sucesso!')

        if not encontrado:
            print(f'Cartão de número {numero} não encontrado.')
    else:
        print('Opção inválida!\n')
    
    input('Pressione Enter para continuar...')
    
    print('1 - Cadastrar nova compra')
    print('2 - Listar compras')
    print('3 - Cadastrar novo cartão')
    print('4 - Listar cartões')
    print('5 - Alterar dados do cartão')
    print('99 - Sair\n\n')

    opcao_escolhida = int(input('Escolha uma opção: '))


print('''
╭━━╮╱╱╱╱╭╮╱╱╱╭━━━╮╱╱╱╱╱╱╭╮╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╭╮╱╱╭╮
┃╭╮┃╱╱╱╭╯╰╮╱╱┃╭━╮┃╱╱╱╱╱╱┃┃╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱╱┃┃╱╱┃┃
┃╰╯╰┳╮╱┣╮╭╋━━┫┃╱╰╋━━┳━┳━╯┃╭━━┳━╮╭━━┳━━┳━┳━┳━━┳━╯┣━━┫┃
┃╭━╮┃┃╱┃┃┃┃┃━┫┃╱╭┫╭╮┃╭┫╭╮┃┃┃━┫╭╮┫╭━┫┃━┫╭┫╭┫╭╮┃╭╮┃╭╮┣╯
┃╰━╯┃╰━╯┃╰┫┃━┫╰━╯┃╭╮┃┃┃╰╯┃┃┃━┫┃┃┃╰━┫┃━┫┃┃┃┃╭╮┃╰╯┃╰╯┣╮
╰━━━┻━╮╭┻━┻━━┻━━━┻╯╰┻╯╰━━╯╰━━┻╯╰┻━━┻━━┻╯╰╯╰╯╰┻━━┻━━┻╯
╱╱╱╱╭━╯┃
╱╱╱╱╰━━╯
''')
