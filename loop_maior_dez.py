contador = 0
soma = 0
 
for i in range(5):
  numeros = float(input("Digite os números: "))
 
  if numeros > 10:
    contador += 1
    soma += numeros
    print("Números maiores que 10: ", numeros)
 
    print("quantidade de números maiores que 10: ", contador)
    print("A soma de Números maiores que 10: ", soma)
 