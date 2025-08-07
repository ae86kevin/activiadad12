diccionario_conductores ={}

cantidad=int(input("Cuantos conductores quiere registrar: "))
for i in range(cantidad):
    print(f"\nIngrese datos del conductor {i+1}")

    nombre=input("Ingrese el nombre del conductor: ")
    diccionario_conductores[nombre]={}

    diccionario_conductores[nombre]["pkg"]=int(input("pkg entregados: "))
    diccionario_conductores[nombre]["zonas"]=input("zonas entregados: ")



def quick_sort(lista):
    if len(lista) <= 1:
        return lista

    pivot = lista[0]
    mayor=[x for x in lista[1:] if x[1]["pkg"]>=  pivot[1]["pkg"]]
    menor=[x for x in lista[1:] if x[1]["pkg"] < pivot[1]["pkg"]]

    return quick_sort(mayor) + [pivot] + quick_sort(menor)



lista_conductores=list(diccionario_conductores.items())
ordenados= quick_sort(lista_conductores)

print("\nconducotes que han entregado mas pkg: ")
for nombre,datos in ordenados:
    print(f"{nombre}: {datos}")


def busqueda_secuncial(lista,buscar):
    if not lista:
        return None


    nombre,datos =lista[0]
    if nombre == buscar:
        return nombre,datos


    return busqueda_secuncial(lista[1:],buscar)

buscar_nombre=input("\nIngrese el nombre para buscar: ")
resultado=busqueda_secuncial(lista_conductores,buscar_nombre)

if resultado:
    nombre,datos =resultado
    print(f"\nEncontrado: {nombre} {datos['pkg']} paquete  zona: {datos['zonas']}")
else:
    print("\nEl conductor no econtrado")









