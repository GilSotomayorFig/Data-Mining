# -*- coding: utf-8 -*-
"""
Created on Mon Jan 27 19:09:04 2025

@author: gilan
"""

import pandas as pd


#Aqui con esta funcion exportamos el archivo aplicano un try/catch por si la ruta ingresada para guardar el archivo es invalida
def exportar_csv(dataframe, nombre_archivo, ruta):
    try:
        dataframe.to_csv(f"{ruta}/{nombre_archivo}.csv")
        print(f"Archivo exportado en: {ruta}/{nombre_archivo}.csv")
    except Exception as e:
        print(f"Error: {e}")

#Aqui se leen los archivos correspondientes a los votos para diputados y presidenciales y se guardan en variables
#con sus respectivos nombres
csv = r"C:\Users\gilan\Downloads\2018_SEE_DIP_FED_MR_NAL_SEC.csv"
excel = r"C:\Users\gilan\Downloads\2018_SEE_PRE_NAL_CAS.xlsx"
dip = pd.read_csv(csv)
pres = pd.read_excel(excel)
############################################################################



#Aqui se generan las claves unicas para identificar y unir los numeros de votos
    
dip["ID"] = (       dip["ID_ESTADO"].astype(str).str.zfill(2) +
                     dip["ID_DISTRITO"].astype(str).str.zfill(2) +
                     dip["ID_MUNICIPIO"].astype(str).str.zfill(3) +
                     dip["SECCION"].astype(str).str.zfill(4))
 
pres["ID"] = (       pres["ID_ESTADO"].astype(str).str.zfill(2) +
                     pres["ID_DISTRITO"].astype(str).str.zfill(2) +
                     pres["ID_MUNICIPIO"].astype(str).str.zfill(3) +
                     pres["SECCION"].astype(str).str.zfill(4))
############################################################################



#Aqui se eligen las columnas que realmente nos interesan del dataframe para eliminar las inutiles por asi decirlo en ambos
#Archivos
dipColumnas = [-1, 2, 6] + list(range(9, 72))
dfDip = dip.iloc[:, dipColumnas]
 
presColumnas = [-1, 2, 6] + list(range(12, 39))
dfPres = pres.iloc[:, presColumnas]

############################################################################

#Se crean los diccionarios para poder usarlos en las siguientes funciones
funcionesAggDip = {}
funcionesAggPres = {}
############################################################################

#Aqui se usa  un for para registrar los datos debajo de las columnas, y dependiendo del tipo de objeto le añade una operacion 
#distinta
for col in dfDip.columns:
    if dfDip[col].dtype == "object":
        funcionesAggDip[col] = "first"
    else:
        funcionesAggDip[col] = "sum"
        
for col in dfPres.columns:
    if dfPres[col].dtype == "object":
        funcionesAggPres[col] = "first"
    else:
        funcionesAggPres[col] = "sum"
############################################################################

#Aqui se agrupan todos los datos por id en cada archivo respectivo   
dfDipGroup = dfDip.groupby("ID").agg({
    col: "first" if dfDip[col].dtype == "object" else "sum"
    for col in dfDip.columns
    })

dfPresGroup = dfPres.groupby("ID").agg({
    col: "first" if dfPres[col].dtype == "object" else "sum"
    for col in dfPres.columns
    })
############################################################################

#aqui se dropean las id ya que nos da error de que son ambiguas ya que estan en columna y contador
dfDipGroup = dfDipGroup.drop("ID", axis = 1)
dfPresGroup = dfPresGroup.drop("ID", axis = 1)
############################################################################

#Aqui se aplica el inner join y se les dan sus identificadores respectivos

dfDipGroup = dfDipGroup.add_suffix("_dip")
dfPresGroup = dfPresGroup.add_suffix("_pre")

df = pd.merge(dfPresGroup, dfDipGroup, how = 'inner', on = "ID")


pruebaError = [
    (('Presidencia', col[:-4]) if col [-4:] == "_pre" else ('Diputados', col[:-4]))
    for col in df.columns
    ]

df.columns = pd.MultiIndex.from_tuples(pruebaError)
############################################################################

#Aqui se exporta el archivo :D
ruta = r"C:\Users\gilan\Downloads"
nombreArchivo = input("Como quieres llamar a tu nuevo aarchivo: ") 
exportar_csv(df, nombreArchivo, ruta)
print("El archivo se exporto correctamente")