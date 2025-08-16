print("Ingresa las notas que recibiste en la escuela")

num1 = int(input("> "))
num2 = int(input("> "))
num3 = int(input("> "))

sumaNotas = num1 + num2 + num3
promedioNotas = sumaNotas // 3

print("El promedio de tus notas es: " +str(promedioNotas))

if promedioNotas >= 90:
    print("Sacaste notas excelentes :D :D")
elif promedioNotas >= 75:
    print("Pasaste la materia :)")
elif promedioNotas >= 60:
    print("Con una recuperación pasas :v")
else:
    print("No pasaste la materia D:")