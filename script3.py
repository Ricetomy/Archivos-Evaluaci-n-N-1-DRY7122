def tipo_acl(numero):
    try:
        numero = int(numero)
    except ValueError:
        return "Entrada inválida. Debes ingresar un número."

    # ACL estándar: 1–99 y 1300–1999
    if (1 <= numero <= 99) or (1300 <= numero <= 1999):
        return "ACL Estándar"

    # ACL extendida: 100–199 y 2000–2699
    elif (100 <= numero <= 199) or (2000 <= numero <= 2699):
        return "ACL Extendida"

    else:
        return "El número no corresponde a una lista de acceso válida"


# Programa principal
numero_acl = input("Ingresa el número de ACL IPv4: ")
resultado = tipo_acl(numero_acl)
print("Resultado:", resultado)