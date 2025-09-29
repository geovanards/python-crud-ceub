import sys
import sqlite3
import banco as inventario

def mostrar_menu():
    print("+ - - I N V E N T Á R I O - - - +")
    print("|      1. Inserir Item          |")
    print("|      2. Listar Item           |")
    print("|      3. Atualizar Item        |")
    print("|      4. Apagar Item           |")
    print("|      0. Sair                  |")
    print("+ - - - - - - - - - - - - - - - +")

def main ():
    inventario.iniciar_banco()
    while (True):
        mostrar_menu()
        opcao = input("Escolha uma Opção: ")

        match opcao:
            case "1":
                nome = input("Nome do item: ")
                tipo = input("Tipo do item: ")
                valor = float(input("Valor do item: "))
                inventario.inserir_item(nome, tipo, valor)
            case "2":
                inventario.listar_itens()

            case "3":
                id_item = int(input("ID do item para atualizar: "))
                novo_nome = input("Novo nome: ")
                novo_tipo = input("Novo tipo: ")
                novo_valor = float(input("Novo valor: "))
                inventario.atualizar_item(id_item, novo_nome, novo_tipo, novo_valor)

            case "4":
                id_item = int(input("ID do item para apagar: "))
                inventario.excluir_item(id_item)

            case "0":
                inventario.fechar_banco()
                print("Saindo, byebye!!!")
                sys.exit(0)
main()

#CREATE - Criar:
#inventario.inserir_item("Espada Vorpal", "Arma", 1000)
#inventario.inserir_item("Escudo de Madeira", "Escudo", 6)

#READ - listar ou ler:
#inventario.listar_itens()

#UPDATE - atuaulizar:
#inventario.atualizar_item("Poção de Cura Maior","Poção", 50.5)
#inventario.atualizar_item(2,"Escudo de Madeira", "Escudo", 6)

#DELETE - Exlcuir:
#inventario.excluir_item(4)