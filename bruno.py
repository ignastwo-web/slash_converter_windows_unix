# Pobieramy dane od użytkownika (odpowiednik cin >> g)
g = input()

# Inicjalizujemy pusty ciąg znaków (odpowiednik string odp="")
# Musi być poza pętlą, aby zbierać wszystkie znaki
odp = ""

# Pętla przechodząca przez każdy znak w g
for i in range(len(g)):
    
    if g[i] == "\\":
        odp += "/"
    else:
        odp += g[i]

print(odp)