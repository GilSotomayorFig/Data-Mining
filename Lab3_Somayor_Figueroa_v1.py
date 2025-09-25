# -*- coding: utf-8 -*-
"""
Created on Mon Mar  3 11:57:00 2025

@author: gilan
"""
#%% informacion
"""
                       Informacion extra del proyecto
En la parte de cuestionario del hogar escogi el cuestionario de informacion de 
los residentes, tambien escogi el cuestionario de salud de adultos. 
Utilice la categoria XIII del cuestionario llamada factores de riesgo. 
Esos seran los cuestionarios con los que trabajare
"""
#%% Importacion de librerias
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
#%%Extraer las variables
def variables(cat): #Esta funcion genera el dic
    xls = pd.ExcelFile(cat)

    dfVar = xls.parse("Variables")
    
    #Brinco de valores vacios
    start_row = 16  # Based on previous inspection
    
    columns = ["Variable", "Posición", "Etiqueta", "Nivel de medición", "Ancho de columna"]
    
    #Escoger las columnas de interes
    dfLimpio = dfVar.iloc[start_row:, :5]
    dfLimpio.columns = columns
    dfLimpio = dfLimpio.dropna(subset=["Variable"]).reset_index(drop=True)
    
    # Crear dictionario con Variable como identificador y Etiqueta como el contenido
    diccionario = dfLimpio.set_index("Variable")["Etiqueta"].to_dict()
    
    return diccionario

catalogo = r"C:\Users\gilan\Downloads\Laboratorio 3 Mineria\adultos_ensanut2023_w_n.Catlogo (1).xlsx"
catalogo2 = r"C:\Users\gilan\Downloads\Laboratorio 3 Mineria\integrantes_ensanut2023_w_n.Catlogo.xlsx"

diccVar1 = variables(catalogo)
diccVar2 = variables(catalogo2)

#Aqui se juntan ambos diccionarios de ambos documentos
diccionarioVariables = {**diccVar1, **diccVar2}


#%% Definicion de funciones necesarias en un futuro


def boxplot(df, var):
    dfLimpio = df[[var]].dropna()
    plt.figure(figsize=(10,5))
    sns.boxplot(y = dfLimpio[var])
    varr = diccionarioVariables[var]
    plt.title(f'Boxplot de la variable {varr}')
    plt.show()
    
def histograma(df, var):
    dfLimpio = df[[var]].dropna()
    dfLimpio[var] = df[var].apply(lambda x: x if x >= 0 else None)
    plt.figure(figsize=(10,5))
    sns.histplot(x = dfLimpio[var])
    plt.xticks(rotation=90)
    varr = diccionarioVariables[var]
    plt.title(f'{varr}')
    plt.show()

def graficaDeBarras(df, var):
    dfLimpio = df[[var]].dropna()
    plt.figure(figsize=(10,5))
    sns.countplot(x=dfLimpio[var], order=dfLimpio[var].value_counts().index)
    plt.xticks(rotation=90)
    varr = diccionarioVariables[var]
    plt.title(f'Diagrama de barras de la variable {varr}')
    plt.show()

def correlacion(df, var1, var2):
    dfLimpio = df[[var1,var2]].dropna()
    
    matrizCorr = dfLimpio.corr()
    plt.figure(figsize=(10,5))
    sns.heatmap(matrizCorr, annot=True, cmap="coolwarm", fmt=".9f")
    plt.xticks(rotation=90)
    vars1 = diccionarioVariables[var1]
    vars2 = diccionarioVariables[var2]    
    plt.title(f'correlacion de {vars1}, {vars2}')

def dispersion(df, var1, var2):
    
    df = df[~df[var1].isin([97, 98, 99])]

    dfLimpio = df[[var1, var2]].dropna()  # Filtrar valores nulos
    
    plt.figure(figsize=(10, 5))
    sns.scatterplot(data=dfLimpio, x=var1, y=var2, alpha=0.7)  # alpha para transparencia
    plt.xlabel(diccionarioVariables.get(var1, var1))  # Etiqueta en español si existe
    plt.ylabel(diccionarioVariables.get(var2, var2))
    plt.title('Diagrama de Dispersión')
    plt.grid(True)
    plt.show()

#%% Importar las bases de datos
dfEncuesta = r"C:\Users\gilan\Downloads\Laboratorio 3 Mineria\dataFrameEsnutAdultos.xlsx"
dfE = pd.read_excel(dfEncuesta)

dfHogar = r"C:\Users\gilan\Downloads\Laboratorio 3 Mineria\dataFrameEsnutIntegrantes.xlsx"
dfH = pd.read_excel(dfHogar)

#%%  Integrar ambas bases de datos en una sola

dfJunto = pd.merge(dfE, dfH, on=['FOLIO_INT','FOLIO_I'], how='inner')

###############################################################################
#Codigo chiquito para verificar que no se hayan duplicado filas o columnas    #
numDuplicados = dfJunto.duplicated().sum()                                    #
numDuplicadosLlave = dfJunto.duplicated(subset=['FOLIO_INT', 'FOLIO_I']).sum()#
                                                                              #
duplicados = dfJunto[dfJunto.duplicated()]                                    #
duplicadosLlave = dfJunto[dfJunto.duplicated(subset=['FOLIO_INT', 'FOLIO_I'])]#
###############################################################################

#%% Escoger las variables
varBoxplot = 'a1302'
varHistograma = 'a1304'
varBarras = 'a1308'
correlacion1 = 'a1302'
correlacion2 = 'a1303'

#%% Llamar a las graficas
boxplot(dfJunto, varBoxplot)
histograma(dfJunto, varHistograma)
graficaDeBarras(dfJunto, varBarras)
correlacion(dfJunto, correlacion1, correlacion2)
dispersion(dfJunto, correlacion1, correlacion2)

#%%