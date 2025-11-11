print("---------------------------------")
print("-------------Menu----------------")
print("---------------------------------")
print("    Obrigado pela viagem       ")
print("           viagem 1             ")
print("    Viagem a Paris/Alojamento  2             ")
print("   Viagem a Paris/Alojamento/Alimentação     ") 
print("        Viagem a Paris/Alojamento/Museus     ")

viagem = 650
Alojamneto = 250
Alimentação = 500
Museus = 400
preço_total = 0
opcao = int(input("Escolha sua Viagem que esta a cima :"))

match opcao:
    case 1:
        preço_total = viagem
    case 2:
        preço_total= viagem + Alojamneto
 
    case 3:
        preço_total = viagem + Alojamneto + Alimentação
    case 4:
        preço_total = viagem + Alojamneto + Museus

    
    case _:
        print("Voce ja gastou Numa Viagem!!")    
        valor = 0

print("Obrigado pela compra!!!")
print("voce gastou {}" .format(preço_total))
