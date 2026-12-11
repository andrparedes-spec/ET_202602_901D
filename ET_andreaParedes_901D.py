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


print(" ======= MENU PRINCIPAL ========")
print("1. copias por genero")
print("2. Busqueda de albums por rango de precio")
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
        
def copias_genero(genero):
    total_copias=0
    generos_buscar=genero.strip().lower()
    for codigo, datos_albums in albums.items():
        genero_album =datos_albums[1].lower()
   
            














