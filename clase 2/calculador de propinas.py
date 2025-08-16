total_comida=int(input("ingrese el costo total de la comida"))
if 0 > total_comida:
    total_comida=0

porcentaje=float(input("ingrese el porcentaje de la propina"))

division=int(input("cuantas personas van a dividir la cuenta"))


if porcentaje < 0:
    porcentaje =0
    
resultado = (total_comida+((porcentaje/100)*total_comida))/division

print("tu resultado es ", resultado)
