#Paso1: Solicitar al cliente que informe su edad

edad = int(input("Ingrese la edad: "))

#Paso2: Verificar si la edad ingresada cumple con el requisito

permitido = True

if edad >= 18:
    permitido = True
else:
    permitido = False

#Paso3: Informar al cliente si puede ingresar o no a la discoteca 

if permitido:
    print("Puede ingresar a la discoteca")
else:
    print("No puede ingresar a la discoteca")




