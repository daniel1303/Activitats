# ACTIVITAT 2.1 -  EXERCICI 1
# Classificar una persona segons la seva edat
edat = int(input("Introdueix la teva edat: "))
if edat < 18:
    print("Menor d'edat")
elif edat <= 64:
    print("Adult")
else:
    print("Jubilat")

 # ACTIVITAT 2.1 - EXERCICI 2
 # Comprobar si una persona te entrada o reserva
te_entrada = True
te_reserva = False
if te_entrada or te_reserva:
    print("Pot passar")
else:
    print("No pot passar")
# ACTIVITAT 2.1 - EXERCICI 3
# Classificar una nota 
nota = 7.5
if nota >= 9:
    print("Excel.lent")
elif nota >= 7:
    print("Notable")
elif nota >= 5:
    print("Aprovat")
else:
    print("Suspès")
# Amb una nota de 7.5 s'imprimeix Notable perque
# La primera condicio es falsa i la segona es certa
# Per aixo no s'arriba a comprovar la condicio d'Aprovat


# ACTIVITAT 2.1 - EXERCICI 4
# Comparar un nombre i una cadena de text

a = 10
b = "10"

# Output que crec que apareixerà:
# False
# True
# True

print(a == b)
print(a == int(b))
print(a != b and a == int(b))
