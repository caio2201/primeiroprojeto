nome = input("Nome: ").upper() #lower()
salario = float(input("Salário: ").replace(',','.'))

#inss
if salario >= 3000:
    inss = salario * 0.11
elif salario >= 2000:
    inss = salario * 0.09
else:
    inss = salario * 0.08

#vale
if salario >= 2000:
    vale = salario * 0.06
else:
    vale = salario * 0.05

#bônus
if salario >= 3000:
    bonus = 300
else:
     bonus = 200
    
#cargo
if salario >= 3000:
    cargo = "Acionista"
elif salario >= 2000:
    cargo = "Gerente"
else:
    cargo = "Vendedor"

salarioLiquido = salario - (inss + vale) + bonus
#salarioLiquido = salario - inss - vale + bonus

#saídas:
print(f"Nome: {nome}")
print(f"Salário: {salario:.2f}".replace('.',','))
print(f"INSS: {inss:.2f}".replace('.',','))
print(f"Vale: {vale:.2f}".replace('.',','))
print(f"Bônus: {bonus:.2f}".replace('.',','))
print(f"Cargo: {cargo}")
print(f"Salário Líquido: {salarioLiquido:.2f}".replace('.',','))