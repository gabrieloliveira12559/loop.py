palavra = "programacao"
cont = 0
for letra in palavra:
    if letra in "aeiou":
        cont += 1
print("Vogais:", cont)
