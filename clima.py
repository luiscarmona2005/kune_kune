clima =""
while clima not in ["soleado", "lluvioso", "nublado"]:  
    print("Clima no reconocido, por favor ingresa 'soleado', 'lluvioso' o 'nublado'.")
    clima = input("¿Cómo está el clima hoy? (soleado, lluvioso, nublado): ").lower()
match clima:
    case "soleado":
        print("¡Disfruta del sol!")
    case "lluvioso":
        print("Lleva un paraguas.")
    case "nublado":
        print("Puede que llueva, ten precaución.")
    case _:
        print("Clima no reconocido, por favor ingresa 'soleado', 'lluvioso' o 'nublado'.")
    