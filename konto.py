class konto:
    def __init__(self, name, startkap):
        self.name = name
        self.startkap = startkap
        print("Konto", self.name ,"wurde erfolgreich ertellt")
        
    def einzahlen(betragIn):
        self.betrag += betragIn
        print("Es wurden erfolgreich", betragIn, "Euro eingezahlt")
        
    def auszahlen(betragAus)