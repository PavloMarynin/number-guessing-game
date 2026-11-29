import random

print("Willkommen zum Zahlenratespiel!")
print("Errate eine Zahl zwischen 1 und 100.")
print("Du hast eine begrenzte Anzahl an Versuchen.")

while True:
    auswahl = input(
        "Wähle eine Schwierigkeit:\n1 für Leicht \n2 für Mittel \n3 für Schwer\n"
    )
    if auswahl == "1":
        print("Du hast Leicht ausgewählt , du hast also 10 Versuche zum Erraten\n")
        versuche = 10
        break

    elif auswahl == "2":
        print("Du hast Mittel ausgewählt , du hast also 5 Versuche zum Erraten\n")
        versuche = 5
        break

    elif auswahl == "3":
        print("Du hast Schwer ausgewählt , du hast also 3 Versuche zum Erraten\n")
        versuche = 3
        break

    else:
        print("Bitte wähle 1, 2 oder 3")

geheime_zahl = random.randint(1, 100)


for versuch in range(1, versuche + 1):
    print("Versuch", versuch, sep="-")

    while True:
        try:
            geratene_zahl = int(input("Welche Zahl vermutest du? "))
        except ValueError:
            print("Gib eine ganze Zahl ein.")
            continue
        if 1 <= geratene_zahl <= 100:
            break
        print("Bitte gib eine Zahl von 1 bis 100")

    if geratene_zahl == geheime_zahl:
        print("Du hast gewonnen!Verbrauchte Versuche : %d" % versuch)
        break

    elif geratene_zahl < geheime_zahl and versuch < versuche:
        print("Deine angegebene Zahl ist kleiner , als die geheime Zahl")

    elif geratene_zahl > geheime_zahl and versuch < versuche:
        print("Deine angegebene Zahl ist grösser , als die geheime Zahl")

else:
    print("Leider hast du verloren , die geheime Zahl ist :", geheime_zahl)
