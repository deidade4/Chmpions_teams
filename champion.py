import numpy as np
import matplotlib.pyplot as plt

datos = np.loadtxt(
    "C:/Users/Personal/Downloads/Champions/input/equiposChampions.csv",
    skiprows=1,
    delimiter=",",
    dtype=str,
    
)


equipos = []
paises = []
ganados = []
empatados = []
perdidos = []
golFavor = []
golContra = []
puntos = []
difGoles = []

for i in range(len(datos)):
    equipos.append(datos[i][0])
    paises.append(datos[i][1])
    ganados.append(int(datos[i][2]))
    empatados.append(int(datos[i][3]))
    perdidos.append(int(datos[i][4]))
    golFavor.append(int(datos[i][5]))
    golContra.append(int(datos[i][6]))

    puntos.append(ganados[i]*3 + empatados[i])
    difGoles.append(golFavor[i]- golContra[i])



tabla = np.column_stack((equipos, puntos, difGoles))
np.savetxt(
    "C:/Users/Personal/Downloads/Champions/tablaequiposChampions.csv",
    tabla,
    delimiter=",",
    fmt="%s",
    header="Equipo,Puntos,DiferenciaGoles",
    comments="",
    encoding="utf-8",
)


plt.ylim(0,20)
plt.figure(figsize=(12, 8))
plt.bar(equipos, puntos)
plt.title("Puntos - Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntos")
plt.tight_layout()
plt.savefig("puntos_champions.png")
plt.show()