  #condiciones: personas menores de 25 años y que sean estudiantes tendrán descuento
              # personas menores de 25 años o sean estudiantes, tendran un descuento parcial
              # personas mayores de 25 años que no son estudiantes, no tendrán descuento.

edad = int (input("Ingrese su edad: "))
estudiante = input("Es estudiante? Ingrese si/no: ")

if edad < 25 and estudiante =="si":
    print ("Usted tiene un descuento para estudiantes.")
elif edad < 25 or estudiante == "si":
    print ("Usted tiene un descuento parcial para estudiantes.")
else:
    print ("Usted no tiene descuento.")
    