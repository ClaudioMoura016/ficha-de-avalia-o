semana = int(input("insira o numero de 1 á 7: "))
 
match semana:
    case 1:
        print("domingo")
    case 2:
        print("Segunda-feira")    
    case 3:
        print("terça-feira")
    case 4:
        print("quarta-feira") 
    case 5:
        print("quinta-feira")      
    case 6:
        print("sexta-feira")
    case 7:
        print("sabado")
    case _:
        print("dia Invalido da semana")