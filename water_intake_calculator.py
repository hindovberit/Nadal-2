klaasid = int(input("Mitu klaasi vett oled joonud? "))
protsent = klaasid * 250 / 2000 * 100
print(f"Päevanormist täidetud: {protsent:.1f}%")
if protsent < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif protsent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")
