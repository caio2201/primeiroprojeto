x = int(input("1º Valor:"))
y = int(input("2º Valor:"))
print(" + soma")
print(" - subtração")
print(" * multiplicação")
print(" / divisão")
op = input("Escolha uma operação: ")
match op:
    case "+":
        soma = x + y
        print(f"{x} + {y} = {soma}")
        #print(f"{x + y}")
    case "-":
        sub = x - y
        print(f"{x} - {y} = {sub}")
        #print(f"{x - y}")
    case "*":
        mult = x * y
        print(f"{x} X {y} = {mult}")
        #print(f"{x - y}")
    case "/":
        divi = x / y
        print(f"{x} : {y} = {divi}")
        #print(f"{x - y}")
    case _:
        print("Opção Inválida")