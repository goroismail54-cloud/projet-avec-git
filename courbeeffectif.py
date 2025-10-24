
# Exercice 4 : Courbe des effectifs


import numpy as np
import matplotlib.pyplot as plt

studentsAge = np.array([19,17,21,18,19,19,22,23,20,18,21,24,
                        19,22,20,18,22,21,19,20,19,23,21,18,
                        20,19,20,20,19,20])


valeurs, effectifs = np.unique(studentsAge, return_counts=True)


print("Série (xi, ni) :")
for xi, ni in zip(valeurs, effectifs):
    print(f"Âge = {xi}, Effectif = {ni}")


plt.plot(valeurs, effectifs, marker='o', linestyle='-', color='blue')
plt.title("Courbe des effectifs selon l'âge")
plt.xlabel("Âge (xi)")
plt.ylabel("Effectif (ni)")
plt.grid(True)
plt.show()