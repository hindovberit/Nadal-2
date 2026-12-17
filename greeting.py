nimi = input("Sisesta perekonnanimi: ")
sugu = input("Sisesta sugu (m/n): ").lower()
if sugu == "m":
    print(f"Tere, härra {nimi}!")
elif sugu == "n":
    print(f"Tere, proua {nimi}!")
else:
    print(f"Tere tulemast, {nimi}! (sugu ei olegi tähtis).")
