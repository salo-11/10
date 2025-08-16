print ("dame 3 notas")

nota1 = int(input())
nota2 = int(input())
nota3 = int(input())

promedio = (nota1 + nota2 + nota3)/ 3

if promedio >= 35:
    print ("pasaste la materia🥳")    
elif promedio >= 25:
    print ("con una buena recuperación pasas👻")
else:
    print("no pasaste la materia🫣")

print ("tu resultado es: ", promedio)