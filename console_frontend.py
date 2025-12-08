import os
import requests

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


def pede_opcao_do_usuario():
    print('# MENU #\n')
    print('1 - Listar cartões')
    print('2 - Listar compras')
    print('3 - Calcular total gasto no cartão')
    print('4 - Relatório de gastos por categoria')
    print('5 - Cadastrar nova compra')
    print('99 - Sair\n\n')

    opcao = int(input('Escolha uma opção: '))
    return opcao


def busca_cartoes():
    resposta = requests.get('http://localhost:8000/api/cartoes')
    cartoes = resposta.json()

    return cartoes

def lista_cartoes():
    cartoes = busca_cartoes()

    if len(cartoes) == 0:
        print('Nenhum cartão cadastrado!\n')
    else:
        print('Cartões cadastrados:')

        for cartao in cartoes:
            print(f'Número: {cartao["numero"]}, Titular: {cartao["titular"]}')
        
        print()


def cadastra_compra():
    numero = input('Informe o número do cartão usado na compra: ')
    valor = float(input('Informe o valor da compra: R$ '))
    data = input('Informe a data da compra (DD/MM/AAAA): ')
    categoria = input('Informe a categoria da compra: ')

    dados_compra = {
        "valor": valor,
        "data": data,
        "categoria": categoria
    }
    
    requests.post(f'http://localhost:8000/api/cartoes/{numero}/compras', json=dados_compra)
    print(f'Compra de R$ {valor:.2f} cadastrada com sucesso no cartão {numero}!\n')


def lista_compras():
    cartoes = busca_cartoes()

    if len(cartoes) == 0:
        print('Nenhum cartão nem compra cadastrada!\n')
    else:
        for cartao in cartoes:
            print(f'Compras do cartão {cartao["numero"]} ({cartao["titular"]}):')
            
            if len(cartao['compras']) == 0:
                print('  - Nenhuma compra cadastrada.')
            else:
                for compra in cartao['compras']:
                    print(f'  - Valor: R$ {compra["valor"]:.2f}, Data: {compra["data"]}, Categoria: {compra["categoria"]}, Status: {compra["status"]}')
            print()


def calcula_total_gasto():
    cartoes = busca_cartoes()

    if len(cartoes) == 0:
        print('Nenhum cartão nem compra cadastrada!\n')


    numero = input('Informe o número do cartão para calcular o total gasto: ')
    for cartao in cartoes:
        if cartao['numero'] == numero:
            print(f'Total gasto no cartão {cartao["numero"]}: R$ {cartao["total_gasto"]:.2f}\n')
            return

    print(f'Cartão {numero} não cadastrado.\n')
    

def calcula_gastos_por_categoria():
    cartoes = busca_cartoes()

    if len(cartoes) == 0:
        print('Nenhum cartão nem compra cadastrada!\n')
    else:
        for cartao in cartoes:            
            print(f'Gastos por categoria no cartão {cartao["numero"]} ({cartao["titular"]}):')
            for categoria, total in cartao['gastos_por_categoria'].items():
                print(f'  - {categoria}: R$ {total:.2f}')
        
        print()



########################
## INÍCIO DO PROGRAMA ##
########################
exibe_logo_bytecard()


opcao_escolhida = pede_opcao_do_usuario()

while opcao_escolhida != 99:
    os.system('clear' if os.name == 'posix' else 'cls')

    print(f'Opção {opcao_escolhida} escolhida...\n')
    
    if opcao_escolhida == 1:
        lista_cartoes()
    elif opcao_escolhida == 2:
        lista_compras()
    elif opcao_escolhida == 3:
        calcula_total_gasto()
    elif opcao_escolhida == 4:
        calcula_gastos_por_categoria()
    elif opcao_escolhida == 5:
        cadastra_compra()
    else:
        print('Opção inválida!\n')

    input('Pressione Enter para continuar...')
    opcao_escolhida = pede_opcao_do_usuario()

#####################
## FIM DO PROGRAMA ##
#####################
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