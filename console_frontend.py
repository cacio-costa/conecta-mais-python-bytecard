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


def lista_cartoes(cartoes):
    if len(cartoes) == 0:
        print('Nenhum cartão cadastrado!\n')
    else:
        print('Cartões cadastrados:')

        for cartao in cartoes.values():
            print(cartao)
        
        print()


def cadastra_compra(cartoes):
    numero = input('Informe o número do cartão usado na compra: ')

    if not numero in cartoes:
        print(f'Cartão {numero} não cadastrado.\n')
    else:
        valor = float(input('Informe o valor da compra: R$ '))
        data = input('Informe a data da compra (DD/MM/AAAA): ')
        categoria = input('Informe a categoria da compra: ')

        cartao = cartoes[numero]
        cartao.registra_compra(valor, data, categoria)

        print(f'Compra de R$ {valor:.2f} cadastrada com sucesso no cartão {numero}!\n')


def lista_compras(cartoes):
    if len(cartoes) == 0:
        print('Nenhum cartão nem compra cadastrada!\n')
    else:
        for cartao in cartoes.values():
            print(f'Compras do cartão {cartao.numero} ({cartao.titular}):')
            
            if len(cartao.compras) == 0:
                print('  - Nenhuma compra cadastrada.')
            else:
                for compra in cartao.compras:
                    print(f'  - {compra}')

            print()


def calcula_total_gasto(cartoes):
    numero = input('Informe o número do cartão para calcular o total gasto: ')

    if not numero in cartoes:
        print(f'Cartão {numero} não cadastrado.\n')
    else:
        cartao = cartoes[numero]
        total_gasto = cartao.calcula_total_gasto()

        print(f'Total gasto no cartão {numero}: R$ {total_gasto:.2f}\n')


def calcula_gastos_por_categoria(cartoes):
    if len(cartoes) == 0:
        print('Nenhum cartão nem compra cadastrada!\n')
    else:
        for cartao in cartoes.values():
            gastos_por_categoria = cartao.calcula_gastos_por_categoria()
            
            print(f'Gastos por categoria no cartão {cartao.numero} ({cartao.titular}):')
            for categoria, total in gastos_por_categoria.items():
                print(f'  - {categoria}: R$ {total:.2f}')
        
        print()



########################
## INÍCIO DO PROGRAMA ##
########################
exibe_logo_bytecard()

# carrega as compras do arquivo ao iniciar o programa
cartoes = {}
opcao_escolhida = pede_opcao_do_usuario()

while opcao_escolhida != 99:
    os.system('clear' if os.name == 'posix' else 'cls')

    print(f'Opção {opcao_escolhida} escolhida...\n')
    
    if opcao_escolhida == 1:
        lista_cartoes(cartoes)
    elif opcao_escolhida == 2:
        lista_compras(cartoes)
    elif opcao_escolhida == 3:
        calcula_total_gasto(cartoes)
    elif opcao_escolhida == 4:
        calcula_gastos_por_categoria(cartoes)
    elif opcao_escolhida == 5:
        cadastra_compra(cartoes)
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