import sqlite3

povezava = sqlite3.connect("svet.sqlite")

class Drzava:

    def __init__(self, id, ime, kontinent, povrsina):
        self.id = id
        self.ime = ime
        self.kontinent = kontinent
        self.povrsina = povrsina

    @staticmethod  # to pomeni, da metoda ni odvisna od konkretne drzave
    def velike_drzave(min_velikost):
        sql = """
        SELECT id, ime, id_kontinenta, povrsina
        FROM drzava
        WHERE povrsina > ?
        """
        rezultat = []
        for id, ime, kontinent, povrsina in povezava.execute(sql, [min_velikost]):
            drzava = Drzava(id, ime, kontinent, povrsina)
            rezultat.append(drzava)
        return rezultat


class Kontinent:

    def __init__(self, id, ime):
        self.id = id
        self.ime = ime

    @staticmethod
    def vsi_kontinenti():
        sql = "SELECT id, ime FROM kontinent"
        kontinenti = []
        for id, ime in povezava.execute(sql):
            kontinenti.append(Kontinent(id, ime))
        return kontinenti

    def drzave(self):
        sql = """
        SELECT id, ime, id_kontinenta, povrsina
        FROM drzava
        WHERE id_kontinenta = ?
        """
        drzave = []
        for id, ime, id_kontinenta, povrsina in povezava.execute(sql, [self.id]):
            drzava = Drzava(id, ime, id_kontinenta, povrsina)
            drzave.append(drzava)
        return drzave