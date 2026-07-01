def menu():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Agregar paciente.")
        print("2. Buscar paciente.")
        print("3. Eliminar paciente.")
        print("4. Actualizar estado.")
        print("5. Mostrar pacientes.")
        print("6. Salir.")
        print("====================================")
        break
        
def opcion():
    try:
        while True:
            opc = int(input("Seleccione una opción: "))
            
            if opc < 1 or opc > 6:
                print("Ingrese un valor dentro de 1 y 6.")
            
            
            
            return opc
        
    except ValueError:
        print("Ingrese un valor numérico.")
        
def recibe(registro, nom2):
    if nom2 == registro["Paciente"]:
        for i in range(len(registro["Paciente"])):
            print(f"Paciente {registro["Paciente"]} posición {i+1}")
            
    else:
        print("no existe")
        
        
while True:
    menu()
    op = opcion()

    if op == 1:
        nombre = []
        registro = {"Paciente" : nombre}


        def validr_nom(nom):
            if " " in nom:
                print("El nombre del paciente no se ha podido registrar el nombre del paciente, intentelo nuevamente.")
                return False
            else:
                print("Nombre del paciente registrado.")
                registro["Paciente"] = nom
                return True
    
        def validar_edad(edad):
            if edad <= 0:
                print("La edad ingresada no es valida.")
                return False
            else:
                print("La edad ha sido ingresada correctamente")
                registro["Edad"] = edad
                return True

        def validar_temp(Temp):
            if 35.0 <= Temp <= 42.0:
                print("La temperatura del paciente ha sido registrada correctamente")
                registro["Temperatura"] = Temp
                return True
            else:
                print("La temperatura ingresada no entra en el rango, por favor ingrese una temperatura valida")
                return False
        while True:
            while True:
                nom = str(input("Ingrese el nombre del paciente: "))
                validar = validr_nom(nom)
                if validar == True:
                    break 
            while True:
                edad = int(input("Ingrese la edad del paciente: "))
                validar_2 = validar_edad(edad)
                if validar_2 == True:
                    break
            while True:
                Temp = float(input("Ingrese la temperatura del paciente: "))
                validar_3 = validar_temp(Temp)
                if validar_3 == True:
                    break
                
            break
    
    if op == 2:
        nom2 = input("Ingrese el nombre del usuario: ")
        recibe(registro, nom2)
        print(registro["Paciente"])
                
    if op == 3:
        nomrmv = input("Ingrese los datos del usuario que desea eliminar: ")
        if nomrmv == registro["Paciente"]:
            list.remove(nomrmv)
            print("Se ha removido los datos del usuario con éxito.")
        else:
            print("No se encontró un usuario con el nombre especificado.")
        
    if op == 4:
        
        print("OP 4")
    
    if op == 5:
        
        print("OP 5")
    
    if op == 6:
        print("Gracias por usar el sístema. Vuelva pronto.")
        break