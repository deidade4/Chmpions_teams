import numpy as np

datos = np.loadtxt(
    "C:/Users/Estudiante/Downloads/equipos Champions.csv",
    skiprows=1,
    delimiter=",",
    dtype=str,
)

print(datos)

equipos=[] 
pais=[]
pGanados=[]

pEmpate=[] 

pPerdido=[] 

golFavor=[] 

golContra=[] 

for i in range (0, datos [0].size):
    equipos.append(datos[i][0])
    pais.append(datos[i][1])
    pGanados.append(datos [i] [2])
    pEmpate.append(datos[i][3])
    pPerdido.append(datos[i][4])
    golFavor.append(datos [i] [5])
    golContra.append(datos [i][6])
print(pais, pGanados,pEmpate,pPerdido,golFavor, golContra)