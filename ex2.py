opcao = input("Selecione a ou b:")

match opcao:
    case 'a':
        print("A")
    case 'b':
        print("B")
    case _:
        print("opção a ou b") 