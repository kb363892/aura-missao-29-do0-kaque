texto = input("Digite um texto: ")
 
maiusculas = 0
minusculas = 0
 
for letra in texto:
    if "A" <= letra <= "Z":
        maiusculas += 1
    elif "a" <= letra <= "z":
        minusculas += 1
 
print("Número de letras maiúsculas:", maiusculas)
print("Número de letras minúsculas:", minusculas)