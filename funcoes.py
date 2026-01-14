#Função para ler uma lista passada como parâmetro
def ler_lista(lista):

    if lista == []:
        print("Não á itens na lista!")
        return
    
    else:
        for indice, item in enumerate(lista):
            print(f"Índice: {indice} | Item: {item}", sep="\n")


#Função para inserir uma tarefa em uma lista passada como parâmetro
def inserir_lista(lista):

    entrada = input("Digite a tarefa que deseja inserir na lista: ")
    lista.append(entrada)

    print()
    print(f"a tarefa '{entrada}' foi inserido(a) com sucesso na lista!")


#Função para excluir itens de um lista a partir do índice
def excluir_item_lista(lista):
    if lista == []:
        print("Não á itens na lista!")
        return
    
    ler_lista(lista)
    print()

    indice_entrada_usuario = input("Digite o item que quér excluir a partir do índice: ")

    try:
        indice = int(indice_entrada_usuario) # Converte a entrada para número
        
        # Verifica se o índice existe na lista
        if 0 <= indice < len(lista):
            item_removido = lista.pop(indice) # .pop() remove e retorna o item
            print(f"Tarefa '{item_removido}' excluída com sucesso!")
        else:
            print("Erro: Esse índice não existe na lista!")
            
    except ValueError:
        print("Erro: Digite apenas números inteiros para o índice!")

def limpar_lista(lista):
    if lista == []:
        print("Não á itens na lista!")
        return

    else:
        lista.clear()
        print("A lista foi limpa e não existe mais tarefas nela!")