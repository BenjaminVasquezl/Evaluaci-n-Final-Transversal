#Benjamin Vasquez
recorridos = {'R001': ['Santiago', 'Valparaiso', 120, 'normal', 'dia', True],
              'R002': ['Santiago', 'Concepcion', 500, 'cama', 'noche', True],
              'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'dia', False ],
              'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'dia', True],
              'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
              'R006': ['Santiago', 'Rancagua', 90, 'normal', 'dia', True]}

venta = {'R001': [7990, 20],
         'R002': [25990, 0],
         'R003': [1990, 35],
         'R004': [12990, 8],
         'R005': [18990, 3],
         'R006': [4990, 12]}

def asientos_origen (origen):
    Total = 0
    for codigo in recorridos:
        if recorridos [codigo][0].lower() == origen.lower():
            Total += venta [codigo][1]
    print ("La cantidad de asientos es de:", Total)

def busqueda_precio (p_min, p_max):
    resultado = []
    for codigo in recorridos:
        precio = venta[codigo][0]
        cantidad = venta [codigo][1]
        if p_min <= precio <= p_max and cantidad != 0:
            resultado.append (recorridos [codigo][0] + "--" + recorridos [codigo][1] + "--" + codigo)
    resultado.sort()
    if len (resultado) == 0:
        print("No hay viajes en ese rango de precios")
    else:
        print("Los viajes entre los precios que consultas son: ", resultado)
    
def actualizar_precio (codigo, p):
    if codigo in venta:
        venta[codigo][0] = p
        return True
    return False


def validar_codigo(codigo):

  return codigo.strip() != ""
def validar_origen(origen):

  return origen.strip() != ""
def validar_destino(destino):

  return destino.strip() != ""

def validar_distancia(distancia):

  return distancia > 0

def validar_asientos(asientos):

  return asientos >= 0

def validar_bus(tipo):

  return tipo in ["normal", "semi-cama", "cama"]

def validar_servicio(servicio):

  return servicio in ["dia", "noche"]


while True:
    print("===MENU PRINCIPAL===")
    print("1. Asientos por ciudad de origen")
    print("2. Busqueda de recorridos por rango de precios")
    print("3. Actualizar precio de recorrido") 
    print("4. Agregar recorrido")
    print("5. Eliminar recorrido")
    print("6. Salir")
    
    opcion = input("Ingrese una opcion: ")

    if opcion == "1":
        origen = input("Ingrese destino a consultar: ")
        asientos_origen (origen) 
    
    elif opcion == "2":
        while True:
            try:
                p_min = int(input("Ingrese el precio minimo: "))
                p_max = int(input("Ingrese el precio maximo: "))
                break
            except:
                print("Debe ingresar valores enteros. ")
        busqueda_precio(p_min, p_max)
    
    elif opcion == "3":
        while True:
            codigo = input("Ingrese un recorrido a actualizar: ")
            precio = int(input("Ingrese el nuevo precio: "))
            resultado = actualizar_precio (codigo, precio)
            if resultado == True:
                print("Precio actualizado")
            else:
                print("El codigo no existe")
            respuesta = input("¿Desea actualizar otro precio (s/n)? ")
            if respuesta == "no":
                break
    
    elif opcion == 4:

        codigo = input("Codigo: ").upper()
        if not validar_codigo(codigo):
            print("Codigo inválido.")
        elif codigo in recorridos:
            print("El código ya existe.")
        else:
            origen = input("Origen: ")
        if not validar_origen(origen):
            print("Origen inválido.")
            continue
        destino = input("Destino: ")
        if not validar_destino(destino):
            print("Destino inválido.")
            continue
        try:
            distancia = int(input("Distancia (km): "))
        except:
            print("Distancia inválida.")
            continue
        if not validar_distancia(distancia):
            print("La distancia debe ser mayor que 0.")
            continue
        tipo = input("Tipo de bus (normal/semi-cama/cama): ").lower()
        if not validar_bus(tipo):
            print("Tipo de bus inválido.")
            continue
        servicio = input("Servicio (dia/noche): ").lower()
        if not validar_servicio(servicio):
            print("Servicio inválido.")
            continue
        disponible = input("¿Disponible? (s/n): ").lower()
        if disponible == "s":
            disponible = True
        else:
            disponible = False
        try:
            precio = int(input("Precio: "))
            asientos = int(input("Cantidad de asientos: "))
        except:
            print("Datos inválidos.")
            continue
        if not validar_asientos(asientos):
            print("Cantidad de asientos inválida.")
            continue
        recorridos[codigo] = [
        origen,
        destino,
        distancia,
        tipo,
        servicio,
        disponible

      ]
        venta[codigo] = [precio, asientos]
        print("Recorrido agregado correctamente.")

    elif opcion == "5":
         break
         
    elif opcion == "6":
        break
    
    else:
        print("Debe seleccionar una opcion valida.")      



    
