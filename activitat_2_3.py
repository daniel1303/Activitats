# ACTIVITAT 2.3 - METODES DE STRINGS I VALIDACIONS

# EXERCICI 1 - VALIDACIO D'EMAIL

email = "  Usuari@Exemple.COM  "

# Netejar espais i convertir a minuscules
email_net = email.strip().lower()

print("Email net:", email_net)

# Comprovar si conte @
if "@" in email_net:
    print("Format probablement valid")
else:
    print("Format invalid")

# Comprovar que nomes hi ha un @
if email_net.count("@") == 1:
    print("Valid")
else:
    print("Invalid")
    # EXERCICI 2 - METODES DE STRINGS

frase = "El gat menja peix i el gos menja pinso"

# Separar la frase en paraules
paraules = frase.split()
print("Nombre de paraules:", len(paraules))

# Substituir menja per mengen
frase_nova = frase.replace("menja", "mengen")
print("Frase modificada:", frase_nova)

# Buscar la posicio de peix
posicio = frase.find("peix")
print("Posicio de peix:", posicio)
# EXERCICI 3 - PALINDROMS

paraula = input("Introdueix una paraula: ")

paraula = paraula.lower()

if paraula == paraula[::-1]:
    print("Es un palindrom")
else:
    print("No es un palindrom")
    # EXERCICI 4 - METODE FIND()

# Prediccio:
# "Hola Mon".find("xyz") retorna -1
# perque no troba aquesta cadena de text.

resultat = "Hola Món".find("xyz")
print("Resultat de find:", resultat)

# No es recomana utilitzar find() directament amb if,
# perque -1 es considera True i 0 es considera False.