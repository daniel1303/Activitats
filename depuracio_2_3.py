# ACTIVITAT 2.3 - DEPURACIO CORREGIDA

contrasenyes = ["Contra senya123", "Contrasenya123", " Contrasenya123"]

for password in contrasenyes:
    print("Contrasenya:", repr(password))

    if password.find(" ") == -1:
        print("Vàlida: no conté espais")
    else:
        print("Invàlida: conté espais")

    print()

# L'error era utilitzar find() directament dins de l'if.
# find() retorna -1 si no troba l'espai, però -1 es considera True.
# Per això cal comprovar explícitament si el resultat és -1.