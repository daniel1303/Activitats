# Apartat 1

numero = 10

while numero >= 1:
    print(numero)
    numero -= 1

print("Compte enrere acabat")    

# Apartat 2

# Creo que el while se ejecuta 4 veces
# El ultimo valor que se imprimira sera 3

x = 0

while x < 4 :
    print(x)
    x += 1


# Apartat 3

while True:
    numero = int(input("Introdueix un numero: "))

    if numero == 0:
        break

print("Fi")

# Apartat 4

numero = 10

while numero >= 1:
    if numero == 5:
        print("Aturat a la meitat")
        break
    print(numero)
    numero -= 1 