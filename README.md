# Number Guessing Game

Teste dein Gespür für Zahlen in einem kleinen Ratespiel für die Kommandozeile. Der Computer wählt zufällig eine Zahl zwischen 1 und 100. Dein Ziel ist es, sie zu erraten, bevor dir die Versuche ausgehen.

Das Projekt ist in Entwicklung.

## Spiel starten

Du brauchst Python 3. Öffne den Projektordner im Terminal und führe diesen Befehl aus.

```bash
python3 number_guessing_game.py
```

## Spielablauf

1. Das Spiel begrüßt dich und zeigt die Regeln an.
2. Du wählst einen Schwierigkeitsgrad und gibst eine ganze Zahl zwischen 1 und 100 ein. Bei einer ungültigen Eingabe kannst du erneut tippen. Gezählt werden nur gültige Tipps.
3. Bei einem falschen Tipp erfährst du, ob die gesuchte Zahl höher oder niedriger ist, solange du noch Versuche übrig hast.
4. Bei einem richtigen Tipp zeigt das Spiel an, wie viele Versuche du gebraucht hast und wie lange die Runde gedauert hat. Die Spielzeit beginnt nach der Schwierigkeitsauswahl und wird in ganzen Sekunden angezeigt.
5. Sind alle Versuche aufgebraucht, zeigt das Spiel die geheime Zahl an.

## Schwierigkeitsgrade und Extra-Hinweise

| Schwierigkeitsgrad | Versuche | Extra-Hinweis bei einem falschen Tipp |
| --- | ---: | --- |
| Leicht | 10 | Beim 5. Versuch |
| Mittel | 5 | Beim 3. Versuch |
| Schwer | 3 | Beim 2. Versuch |

Der Extra-Hinweis verrät dir, ob die gesuchte Zahl gerade oder ungerade ist.

## Neue Runde

Nach einem Sieg oder einer Niederlage fragt dich das Spiel, ob du noch einmal spielen möchtest.

- **1 für Ja** – Du wählst erneut die Schwierigkeit und der Computer zieht eine neue geheime Zahl.
- **2 für Nein** – Das Spiel endet.

Bei einer ungültigen Antwort erscheint die Frage erneut.
