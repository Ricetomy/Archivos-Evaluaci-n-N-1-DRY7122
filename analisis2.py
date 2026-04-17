import json
from datetime import datetime


with open("myfile.json", "r") as json_file:
    ourjson = json.load(json_file)

token = (
    ourjson.get("token") or
    ourjson.get("access_token") or
    ourjson.get("data", {}).get("token")
)

expira = (
    ourjson.get("expires") or
    ourjson.get("expires_in") or
    ourjson.get("data", {}).get("expires")
)


print("Token:", token)


if expira is None:
    print("No se pudo encontrar el tiempo de expiración en el JSON.")
else:
    try:
        expira = float(expira)
        ahora = datetime.now().timestamp()

        
        if expira > 1000000000:
            tiempo_restante = expira - ahora
            print("Tiempo restante (segundos):", int(tiempo_restante))

       
        else:
            print("Tiempo de vida del token (segundos):", int(expira))

    except ValueError:
        print("El valor de expiración no es válido.")