print("banana")
print("maça")
#daqui pra baixo
fruta = input("escolha a fruta: ").lower()
match fruta:
    case "maça":
        print("é uma maçã")
    case "banana":
        print("é uma banana")
    case _:
        print("escolha errada - é outra fruta")

