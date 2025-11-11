numero = int(input("Digite um número inteiro: "))

match numero:
    case 1:
        print("o nº digitado foi 1")
    case 2:
        print("eu sei qual o numero digitado,")
        print("o digito foi 2")
    case 3:
        print("o nº digitado foi 3 ou 4")
    case 4:
        print("o nº digitado foi 3 ou 4")
    case 5 | 6 | 7 | 8 | 9 | 10:
        print("o nº digitado está entre 3 e 10")
    case _:
        print("o digito não está entre o 1 e o 10")