def datos_empleado(nombre,cargo,anios):
    print(f"El empleado {nombre} trabaja como {cargo} y tiene {anios} años de experiencia.")
   
    if anios > 5:
        print("Empleado con experiencia senior.")
    print("--------------------------------------------------------------------------------")

nombre = input("Digite nombre: ")
cargo = input("Digite cargo: ")
anios = int(input("Digite anios de experiencia: "))

datos_empleado(nombre,cargo,anios)

datos_empleado("Ismael","Administrador",5)
datos_empleado("Job","Repartidor",7)

