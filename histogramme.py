# ===============================
# Exercice 5 : Histogramme des tranches d'âge
# ===============================

import numpy as np
import matplotlib.pyplot as plt

members_age = np.array([
    22, 28, 34, 42, 19, 30, 41, 27, 33, 23,
    29, 37, 40, 25, 31, 36, 20, 38, 26, 35,
    21, 32, 39, 24, 43, 44, 45, 46, 47, 48,
    49, 50, 51, 52, 53, 54, 55, 56, 57, 58,
    59, 60, 61, 62, 63, 64, 65, 66, 67, 68
])

# Définition des tranches d'âge
bins = [15, 25, 35, 45, 55, 65, 75]  # bornes des tranches

# Calcul des effectifs par tranche
effectifs, bornes = np.histogram(members_age, bins=bins)

# Affichage des tranches et effectifs
for i in range(len(effectifs)):
    print(f"Tranche {bornes[i]} - {bornes[i+1]} ans : {effectifs[i]} membres")

# Tracé de l'histogramme
plt.hist(members_age, bins=bins, edgecolor='black', color='skyblue')
plt.title("Histogramme des tranches d'âge des membres")
plt.xlabel("Tranches d'âge (ans)")
plt.ylabel("Effectif")
plt.grid(axis='y')
plt.show()