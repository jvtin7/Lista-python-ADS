a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

soma = a + b
print("Soma:", soma)

if (a > b):
    print("O maior é:", a)
elif (b > a):
    print("O maior é:", b)
else:
    print("Os números são iguais")