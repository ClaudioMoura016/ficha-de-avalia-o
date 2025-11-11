numero = int(input("Digite um numero 1 a 10 :"))

match numero:
    case 1:
        print("voce digitou 1")
    case 2:
        print("voce digitou 2")
    case 3:
        print("voce digitou 3 ou 4")    
    case 4:
        print("digitou entre 5 e 10")    
    case _:
        print("senão o digito não está entre o 1 e o 10")    