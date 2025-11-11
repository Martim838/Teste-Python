viagem = 500
alojamento = 300
alimentacao = 200
museus = 100

print("----- Menu -----")
print("Opção 1 - Viagem a Paris")
print("Opção 2 - Viagem a Paris/Alojamento")
print("Opção 3 - Viagem a Paris/Alojamento/Alimentação")
print("Opção 4 - Viagem a Paris/Alojamento/Museus")

opcao = int(input("Escolha uma opção (1-4): "))

match opcao:
    case 1:
        total = viagem
      
    case 2:
        total = viagem + alojamento
       
    case 3:
        total = viagem + alojamento + alimentacao
       
    case 4:
        total = viagem + alojamento + museus
       
    case _:
        print("Opção inválida")

print("Na sua viagem vai gastar:", total, "euros")