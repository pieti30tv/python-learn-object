from time import sleep as wait

class Toaster:
    # farbe = "grün"
    # schaechte = 2
    temp = 200
    toasts = 0
    getoastet = False

    def __init__(self, farbe = "grün", schaechte = 2):
        self.__farbe = farbe
        self.__schaechte = schaechte

    @property
    def farbe(self):
        return self.__farbe

    @property
    def schaechte(self):
        return self.__schaechte

    def füllen(self, anzahl):
        if self.toasts + anzahl <= self.schaechte and anzahl > 0:
            self.toasts += anzahl
            print("Toaster wurde mit", self.toasts, "Toasts befüllt.\n")
        else:
            print("Füllen nicht möglich (zu voll oder ungültige Zahl).")

    def leeren(self):
        if self.toasts > 0:
            self.toasts = 0
            self.getoastet = False
            print("Toaster wurde geleert")

    def toasten(self):
        if self.toasts <= 0:
            print("Toasten abgebrochen: Der Toaster ist leer")
        elif self.temp < 150:
            print("Temperatur zu niedrig um zu toasten")
        elif self.temp > 250:
            print("Dieser Toaster kann diese Temperatur nicht erreichen.")
        elif self.temp >= 150 and self.temp <= 250:
            if self.toasts > 0:
                print("Toasten gestartet...")
                if self.temp >= 150 and self.temp < 200:
                    print("Du muss 7 Sekunden warten, bis er fertig ist")
                    wait(7)
                    print("Der Toast wurde getoastet")
                    self.getoastet = True
                elif self.temp >= 200 and self.temp < 220:
                    print("Du muss 4 Sekunden warten, bis er fertig ist")
                    wait(4)
                    print("Der Toast wurde getoastet")
                    self.getoastet = True
                elif self.temp >= 220 and self.temp <= 250:
                    print("Du muss 2 Sekunden warten, bis er fertig ist")
                    wait(2)
                    print("Der Toast wurde getoastet")
                    self.getoastet = True
            else:
                print("Zu wenig Toasts im Toaster")

    def werte(self):
        print("Der Toaster ist", self.farbe + "." )
        print("Er hat", self.schaechte, "Schächte.")
    
        if self.toasts == 0:
            print("Aktuell sind keine Toasts drin.") 
        else:
            print("Aktuell sind", self.toasts, "Toasts drin.")

        if not self.getoastet:
            print("Die Toasts sind nicht getoastet.")
        else:
            print("Die Toasts sind getoastet.")
    
        print("Die Temperatur ist aktuell auf", self.temp, "Grad eingestellt.\n")


toaster = Toaster("grün", 2)

toaster.füllen(2)
toaster.toasten()

#t.werte()
#print(t.farbe)











