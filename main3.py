print("Recibo")

costoComidaTotal = int(input("ingresa el costo total de la comida > "))
porcentajePropina = float(input("ingresa el porcentaje que deseas dejar en propina > "))
personas = int(input("ingresa el numero de personas que van a pagar la cuenta > "))

if porcentajePropina < 0:
    porcentajePropina = 0

if personas <= 0:
    personas = 1

if costoComidaTotal < 0:
    costoComidaTotal = 0

totalPagarIndividual = (costoComidaTotal + ((porcentajePropina / 100) * costoComidaTotal)) / personas

print("Cada persona debe pagar: $" +str(totalPagarIndividual))