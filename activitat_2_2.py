# EXERCICI 1 - CONDICIONAL NIUAT

for x in [8, 7, 0, -3]:
    print("Numero:", x)

    if x > 0:
        if x % 2 == 0:
            print("Positiu i parell")
        else:
            print("Positiu i senar")
    elif x == 0:
        print("Zero")
    else:
        print("Negatiu")

    print()
    # EXERCICI 2 - CONDICIO SENSE NIUAR

for x in [8, 7]:
    if x > 0 and x % 2 == 0:
        print("Positiu i parell")
    elif x > 0 and x % 2 != 0:
        print("Positiu i senar")
        
 # EXERCICI 3 - STRINGS

paraula = "programacio"

# Primer caracter
print("Primer caracter:", paraula[0])

# Ultim caracter amb index negatiu
print("Ultim caracter:", paraula[-1])

# Els 4 primers caracters
print("Quatre primers:", paraula[:4])

# Paraula al reves
print("Paraula al reves:", paraula[::-1])

# Caracters de dos en dos
print("De dos en dos:", paraula[::2])
# EXERCICI 4 - STRINGS IMMUTABLES

paraula = "programacio"

# Prediccio: crec que canviara la primera lletra per P

try:
    paraula[0] = "P"
    print(paraula)
except TypeError:
    print("Error: no es pot modificar un caracter d'un string")

# Els strings son immutables, no es poden modificar directament.