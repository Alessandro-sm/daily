
agenda = open("src/agenda.txt", "a")
contactos = {}

with open("src/agenda.txt", "r") as archivo:
    for linea in archivo:
        partes = linea.strip().split(", ")
        nombre = partes[0]
        numero = partes[1]
        email = partes[2]
        contactos[nombre] = {"numero": numero, "email": email}

while True:
    try:
        print("==================================")
        print("============== MENU ==============")
        print("==================================")
        print("1. Añadir contacto")
        print("2. Buscar contacto")
        print("3. Salir")

        eleccion = int(input("--> "))

        if eleccion >= 1 and eleccion <= 3:
            
            if eleccion == 1:

                nombre = str(input("Ingrese el nuevo contacto: ")).capitalize()
                numero = str(input("Ingrese el numero del nuevo contacto: "))

                while True:

                    caracteres_invalidos = ["&","=","_","'","-","+",",","<",">","!","#",
                                            "$","%","^","*","(",")","[","]","/","?",'"']

                    email = str(input("Ingrese el correo del nuevo contacto: ")).lower()
                    
                    if any(c in email for c in caracteres_invalidos):
                        print("El email contiene caracteres inválidos") 
                        continue

                    if "@" not in email:
                        print("Email invalido")
                        continue
                    
                    break
                    
                contactos[nombre] = {"numero": numero, "email": email}

                agenda.write(nombre + ", ")
                agenda.write(numero + ", ")
                agenda.write(email + "\n")

            elif eleccion == 2:
                
                busqueda = input("Indique el nombre que desea buscar:")

                if busqueda in contactos:
                    print(f"Nombre: {busqueda}")
                    print(f"Numero: {contactos[busqueda]['numero']}")
                    print(f"Email: {contactos[busqueda]['email']}")
                else:
                    print("Usuario no encontrado")

                question = input("Te gustaria volver al menu? (yes/no): ").lower()
                if question != "yes" and question != "y":
                    break        

            else:
                break


    except ValueError:
        print("Ingresa un numero valido")
        break