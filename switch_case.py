#match_case

opcion = input("manzana, pera o platano:")

match opcion:
    case "Manzana":
        print("la Manzana es de color rojo")
    case "Pera":
        print("la Pera es de color verde")
    case "Platano":
        print("el Platano es de color amarillo")