albumes= {
    'AL001': ['Tierra y mar', 'Los porteños','rock', 2018,'SonidoSur',True],
    'AL002': ['Noche eterna','Dark room','metal',2020,'Nightlabel',False],
    'AL003': ['Pop hits 2022','Varios','Pop',2022, 'GlobalBeats',False],
    'AL004': ['Alma Latina','C.Reyes','Salsa',2019, 'RitmoVivo',True],
    'AL005': ['Jazz en casa','The Blue Trio','Jazz', 2021,'BlueNote',False],
    'AL006': ['Electronica 5.0','DJ phantom','Electronica',2023,'WaveSound',False],
}

catalogo = {
    'AL001':[9990,8],
    'AL002':[11990,0],
    'AL003':[7990,15],
    'Al004':[9990,4],
    'AL005':[13990,2],
    'AL006':[8990,7]
    }

def opciones_menu():
    print(" ======= MENU PRINCIPAL ========")
    print("1. copias por genero")
    print("2. Busqueda de albumes por rango de precio")
    print("3. actualizar precio de album")
    print("4. Agregar album")
    print("5. Eliminar album")
    print("6. Salir")
    print(" =================================")

def leer_opciones():
    while True:
        try:
            opcion=int(input("Ingrese una opcion"))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("debe seleccionar una opcion valida")
        except ValueError:
            print("Error: Debe ingresar una opcion valida")


        
def copias_genero(genero,album,catalogo):
    total_copias=0
    genero_buscar=genero.strip().lower()

    for codigo, datos in albumes.items():
        if datos[1].lower()== genero_buscar:

            if codigo in catalogo: 
                total_copias += catalogo[codigo][1]
                print("total de copias disponibles es: {total_copias}")

def busqueda_precio(albumes, genero,catalogo, p_min, p_max):
    encontrados = []

for codigo,datos_catalogo in catalogo.items():
    precio = datos_catalogo[0]
    copias = datos_catalogos[1]

    if p_min <= precio <= p_max  and copias >0:
            if codigo in albumes:
                 titulo=albumes[codigo][1]
                 encontrados.append(f"{titulo}{codigo}")
    
            if len(encontradoa) > 0:
             print("Albumes encontrados")
    else:
        print("No hay albumes en ese rango de precio")

def buscar_codigo(diccionarios,codigo):
    return codigo in

def actualiza_precio(catalogo,nuevo_precio,codigo):
    if buscar_codigo(catalogo,codigo):
    catalogo[codigo][0] =nuevo_precio
    return True

try:
    opcion=int(input("ingrese opcion"))
    if opcion< 1 or opcion 6:
        print("debe seleccionar una opcion valida")
except ValueError:
        print("debe seleccionar una opcion valida")
    
        if opcion==1:
         genero= input("ingrese genero musical")

         elif opcion ==2:
         while True:
                try:
                    if p_min=int(input("ingrese precio minimo"))
                     p_max=int(input("ingrese el precio maximo"))
                     print("el precio minimo deber <=0 y el minimo debe ser >=0")
                    else:
                         break 
                except ValueError:
                 print("debe ingresar valores enteros")
        







            















