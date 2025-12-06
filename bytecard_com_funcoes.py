import pickle, os
from modelos import Cartao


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


def carrega_cartoes_e_compras():
    if os.path.exists('compras'):
        with open('compras', 'rb') as arquivo:
            return pickle.load(arquivo)
    
    return {}


def pede_opcao_do_usuario():
    print('# MENU #\n')
    print('1 - Cadastrar novo cartão')
    print('2 - Listar cartões')
    print('3 - Alterar dados do cartão')
    print('4 - Cadastrar nova compra')
    print('5 - Listar compras')
    print('6 - Cancelar compra')
    print('7 - Calcular total gasto no cartão')
    print('8 - Relatório de gastos por categoria')
    print('9 - Salvar compras em arquivo')
    print('99 - Sair\n\n')

    opcao = int(input('Escolha uma opção: '))
    return opcao


def cadastra_cartao(cartoes):
    numero = input('Informe o número do cartão: ')
    titular = input('Informe o nome do titular do cartão: ')

    novo_cartao = Cartao(numero, titular)
    cartoes[numero] = novo_cartao

    print(f'Cartão {numero} cadastrado com sucesso!\n')


def lista_cartoes(cartoes):
    if len(cartoes) == 0:
        print('Nenhum cartão cadastrado!\n')
    else:
        print('Cartões cadastrados:')

        for cartao in cartoes.values():
            print(cartao)
        
        print()


def altera_dados_de_cartao(cartoes):
    numero = input('Informe o número do cartão a ser alterado: ')

    if numero in cartoes:
        novo_numero = input('Informe o novo número (deixe em branco para manter o atual): ')
        novo_titular = input('Informe o novo titular (deixe em branco para manter o atual): ')

        cartao = cartoes[numero]
        cartao.atualiza_informacoes(novo_numero, novo_titular)

        print('Dados do cartão alterados com sucesso!')
    else:
        print(f'Cartão de número {numero} não encontrado.')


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


def cancela_compra(cartoes):
    numero = input('Informe o número do cartão da compra a ser cancelada: ')

    if not numero in cartoes:
        print(f'Cartão {numero} não cadastrado.\n')
    else:
        cartao = cartoes[numero]

        if len(cartao.compras) == 0:
            print(f'Nenhuma compra cadastrada no cartão {numero}.\n')
        else:
            print('Compras cadastradas:')
            for indice, compra in enumerate(cartao.compras):
                print(f'{indice + 1} - {compra}')

            escolha = int(input('Escolha o número da compra a ser cancelada: '))
            cartao.cancela_compra(escolha - 1)
            
            print('Compra cancelada com sucesso!\n')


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


def salva_compras_em_arquivo(cartoes):
    if len(cartoes) == 0:
        print('Nenhum cartão nem compra cadastrada para salvar!\n')
    else:
        with open('compras', 'wb') as arquivo:
            pickle.dump(cartoes, arquivo)
            print(f'Compras salvas com sucesso!\n')



########################
## INÍCIO DO PROGRAMA ##
########################
exibe_logo_bytecard()

# carrega as compras do arquivo ao iniciar o programa
cartoes = carrega_cartoes_e_compras()
opcao_escolhida = pede_opcao_do_usuario()

while opcao_escolhida != 99:
    os.system('clear' if os.name == 'posix' else 'cls')

    print(f'Opção {opcao_escolhida} escolhida...\n')
    
    if opcao_escolhida == 1:
        cadastra_cartao(cartoes)
    elif opcao_escolhida == 2:
        lista_cartoes(cartoes)
    elif opcao_escolhida == 3:
        altera_dados_de_cartao(cartoes)
    elif opcao_escolhida == 4:
        cadastra_compra(cartoes)
    elif opcao_escolhida == 5:
        lista_compras(cartoes)
    elif opcao_escolhida == 6:
        cancela_compra(cartoes)
    elif opcao_escolhida == 7:
        calcula_total_gasto(cartoes)
    elif opcao_escolhida == 8:
        calcula_gastos_por_categoria(cartoes)
    elif opcao_escolhida == 9:
        salva_compras_em_arquivo(cartoes)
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