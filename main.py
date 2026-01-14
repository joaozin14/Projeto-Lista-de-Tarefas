#Importando bibliotecas e módulos própios
import os
import time
from funcoes import ler_lista
from funcoes import inserir_lista
from funcoes import excluir_item_lista
from funcoes import limpar_lista

#Lista que é usada para ser passada como argumento nas funções
lista = []

while True:
    #Limpar o terminal e dar 1 segundo de tempo afim de deixar mais confortável a utilização para o usuário
    os.system("clear")
    time.sleep(1)

    print("-" * 20, "Seja Bem-Vindo ao seu organizador de Tarefas!", "-" * 20)
    
    print()

    opcao = input("""
        Digite a sua opção(Número):
        1 - Inserir na Lista
        2 - Ver a lista
        3 - Excluir da lista
        4 - Sair
        5 - Limpar Lista

    Opção: """)
    print()

    #O try vai tentar transformar a variável 'opcao' em inteiro
    try:
        opcao = int(opcao)

    #O except retorna o erro e o print pedindo apenas números
    except ValueError as e:
        print(f"Erro '{e}', Por favor, digite apenas números!")
        time.sleep(5)
        continue

    if opcao == 1:
        inserir_lista(lista)
        time.sleep(5)

    elif opcao == 2:
        ler_lista(lista)
        time.sleep(5)

    elif opcao == 3:
        excluir_item_lista(lista)
        time.sleep(5)

    elif opcao == 4:
        ler_lista(lista)
        
        print()
        print("Até mais!")
        break

    elif opcao == 5:
        limpar_lista(lista)
        time.sleep(5)
    
    else:
        print("Digite apenas as opções disponíveis!")
        time.sleep(5)