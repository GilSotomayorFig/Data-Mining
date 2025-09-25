# -*- coding: utf-8 -*-
"""
Created on Wed Feb  5 17:20:59 2025

@author: gilan
"""
import pandas as pd
import matplotlib.pyplot as plt



def obtenerNombreEstado():
    #Diccionario de estados :p
    estados = {
    1: "AGUASCALIENTES",
    2: "BAJA CALIFORNIA",
    3: "BAJA CALIFORNIA SUR",
    4: "CAMPECHE",
    5: "COAHUILA",
    6: "COLIMA",
    7: "CHIAPAS",
    8: "CHIHUAHUA",
    9: "CIUDAD DE MÉXICO",
    10: "DURANGO",
    11: "GUANAJUATO",
    12: "GUERRERO",
    13: "HIDALGO",
    14: "JALISCO",
    15: "MÉXICO",
    16: "MICHOACÁN",
    17: "MORELOS",
    18: "NAYARIT",
    19: "NUEVO LEÓN",
    20: "OAXACA",
    21: "PUEBLA",
    22: "QUERÉTARO",
    23: "QUINTANA ROO",
    24: "SAN LUIS POTOSÍ",
    25: "SINALOA",
    26: "SONORA",
    27: "TABASCO",
    28: "TAMAULIPAS",
    29: "TLAXCALA",
    30: "VERACRUZ",
    31: "YUCATÁN",
    32: "ZACATECAS"
}
    
    #Aqui se imprimen todas las opciones de estado disponibles
    for clave, nombre in estados.items():
        print(f"{clave:}: {nombre}")
    
    num = int(input("\n\nIngresa el numero del estado a revisar: "))
    #Aqui se checa que quede en el intervalo de numeros factibles
    while True:
        if num<0 or 32<num:
                while num<0 or 32<num:
                    print("\nIngresa un numero de estado valido")
                    num = int(input("\nIngresa el numero del estado a revisar: "))
        elif 0<num and num<32:
            print()
        else:
            print("No se como hiciste que ocurriera un error")
            
        #Aqui regreso el estado gracias al identificador recibido y con .get puedo 
        #dar un error si no se ingresa un numero valido
        return estados.get(num)

def obtenerNombrePartido():
    # Diccionario de partidos políticos
    partidos = {
        1: "PAN",
        2: "PRI",
        3: "PRD",
        4: "PVEM",
        5: "PT",
        6: "MC",
        7: "NA",
        8: "MORENA",
        9: "ES",
        10: "PAN_PRD_MC",
        11: "PAN_PRD",
        12: "PAN_MC",
        13: "PRD_MC",
        14: "PRI_PVEM_NA",
        15: "PRI_PVEM",
        16: "PRI_NA",
        17: "PVEM_NA",
        18: "PT_MORENA_ES",
        19: "PT_MORENA",
        20: "PT_ES",
        21: "MORENA_ES"
    }

    #Aqui agrego los candidatos independientes al diccionario del 1 al 38
    for i in range(1, 3):
        partidos[21 + i] = f"CAND_IND{i}"

    #Aqui imprimo todas las opciones del diccionario
    print("\nLista de partidos y candidatos independientes:")
    for clave, nombre in partidos.items():
        print(f"{clave}: {nombre}")

   
    num = int(input("\nIngresa el número del partido o candidato independiente a revisar: "))

    while num not in partidos:
        print("\nIngresa un número válido")
        num = int(input("\nIngresa el número del partido o candidato independiente a revisar: "))

    return partidos[num]


#Aqui se esta importando el archivo
csv = r"C:\Users\gilan\Downloads\creoqueya.csv"

#Aqui se crea el dataframe
df = pd.read_csv(csv, header = [0, 1], index_col = 0)


#Aqui guardo los dataframes especificos para presidencia y diputados para aligerar operaciones
#Futuras
pres = df[('Presidencia')]
dip = df[('Diputados')]

#Aqui sumo los votos de los candidatos independientes y genero una columna nueva con esta informacion
canIndDip = [col for col in dip.columns if col[:8] == 'CAND_IND']
sumaDip = dip[canIndDip].sum(axis = 1)
df[('Diputados', 'VOTOS_IND')] = sumaDip
dip['VOTOS_IND'] = sumaDip

canIndPres = [col for col in pres.columns if col[:8] == 'CAND_IND']
sumaPres = pres[canIndPres].sum(axis = 1)
df[('Presidencia', 'VOTOS_IND')] = sumaPres
pres['VOTOS_IND'] = sumaPres




#Aqui vamos a definir toda la grafica
fig, ax = plt.subplots(figsize = (10, 10))

#El nombre del partido y estado que queremos encontrar y graficar sus votos
nombrePartido = obtenerNombrePartido()
estado = obtenerNombreEstado()

#Aqui realizamos el filtro del dataframe para que se vea mas limpio mas adelante
dipEstado = dip[dip['NOMBRE_ESTADO'] == estado]
presEstado = pres[pres['NOMBRE_ESTADO'] == estado]


#Aqui sacamos los porcentajes para x y y para poder graficarlos
porcDip = (dipEstado[nombrePartido])/(dipEstado['TOTAL_VOTOS'])
porcPres = (presEstado[nombrePartido])/(presEstado['TOTAL_VOTOS'])

# Reemplazar NaN con 0
porcDip = porcDip.fillna(0)
porcPres = porcPres.fillna(0)

#Aqui los igualamos y multiplicamos por 100 para que sea un porcentaje
x = ((porcDip.values) * 100)

y = ((porcPres.values) * 100)


#Aqui se grafica
ax.scatter(x, y, color = 'blue', label = nombrePartido)
ax.axline((0, 0), slope=1, color='red', linestyle='--', label='Identidad')


# Agregar etiquetas y título
ax.set_xlabel("Porcentaje de votos en Diputados")
ax.set_ylabel("Porcentaje de votos en Presidencia")
ax.set_title(f"Relación de votos para {nombrePartido} en {estado}")
ax.legend()


plt.show()

