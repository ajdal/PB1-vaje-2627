"""
Skripta iz Vaj 9 (SQL v Pythonu), delno prirejena za primer zelo majhnega projekta (vaje 10 in 11).

1. Brisanje tabel in ustvarjanje baze je prestavljeno v if __name__ == "__main__" za definicijami funkcij.
Če bomo želeli kakšno funkcijo iz te datoteke uporabiti v drugih delih kode, morda ne bomo želeli, da se celotna baza najprej izbriše in ustvari na novo.

2. Podatke bomo prebrali iz datotek.

3. Izpisovanje podatkov bomo tu preskočili - to spada v tekstovni vmesnik.
"""
import sqlite3
import csv


def dodaj_kontinent(povezava, kontinent):
    """Doda nov kontinent."""
    kurzor = povezava.cursor()
    ukaz = "INSERT INTO kontinent(ime) VALUES (?)"
    try:
        kurzor.execute(ukaz, [kontinent])
        povezava.commit()
    except sqlite3.IntegrityError as e:
        print(f"Napaka pri vstavljanju kontinenta {kontinent}: {e.sqlite_errorname}")
        return False
    return True


def dodaj_drzavo(povezava, kontinent, drzava, povrsina):
    kurzor = povezava.cursor()
    id_kontinenta = kurzor.execute("SELECT id FROM kontinent WHERE ime = ?", [kontinent]).fetchone()[0]
    if id_kontinenta is None:
        return False
    ukaz = """INSERT INTO drzava(ime, id_kontinenta, povrsina)
    VALUES (:ime, :id_kontinenta, :povrsina)
    """
    try:
        kurzor.execute(ukaz, {"ime": drzava, "id_kontinenta": id_kontinenta, "povrsina": povrsina})
        povezava.commit()
    except sqlite3.IntegrityError as e:
        print(f"Napaka pri vstavljanju države {drzava}: {e.sqlite_errorname}")
        return False
    return True


def uvozi_kontinente(povezava, datoteka):
    """Uvozi kontinente iz datoteke."""
    with open(datoteka, encoding="utf8") as dat:
        st_kontinentov = 0
        for vrstica in dat:
            kontinent = vrstica.strip()
            if dodaj_kontinent(povezava, kontinent): # Če smo uspešno dodali kontinent
                st_kontinentov += 1
            # Če ne, bi lahko sprožili napako
    return st_kontinentov
            
    

def uvozi_drzave(povezava, datoteka):
    """Uvozi države iz csv datoteke."""
    st_drzav = 0
    with open(datoteka, encoding="utf8") as dat:
        # Da nam bo lažje, si pomagamo z razredom DictReader iz knjižnice csv. Ta vsako
        # vrstico prebere kot slovar, kjer so ključi imena stolpcev, vrednosti pa vrednosti
        # v posameznih vrsticah.
        for podatek in csv.DictReader(dat):
            kontinent, ime, povrsina = podatek["kontinent"], podatek["drzava"], podatek["povrsina"]
            if dodaj_drzavo(povezava, kontinent, ime, povrsina): # Če smo uspešno dodali državo
                st_drzav += 1
    return st_drzav


if __name__ == "__main__":
    povezava = sqlite3.connect("miniprojekt/svet.sqlite")
    povezava.execute("PRAGMA foreign_keys = ON")
    
    # POZOR! Tule kar nasilno pobrišemo obstoječe tabele v bazi.
    # V praksi je pametno dodati kakšno varovalko.
    povezava.execute("DROP TABLE IF EXISTS kontinent")
    povezava.execute("DROP TABLE IF EXISTS drzava")
    

    # Ustvarimo tabeli kontinent in drzava
    tabela_kontinent = """
    CREATE TABLE kontinent (
        id INTEGER PRIMARY KEY,
        ime TEXT UNIQUE NOT NULL
    );"""

    tabela_drzava = """
    CREATE TABLE drzava (
        id INTEGER PRIMARY KEY,
        ime TEXT UNIQUE NOT NULL,
        id_kontinenta NOT NULL REFERENCES kontinent(id),
        povrsina FLOAT CHECK (povrsina > 0),
        UNIQUE (ime, id_kontinenta)
    );
    """

    povezava.execute(tabela_kontinent)
    povezava.execute(tabela_drzava)
    povezava.commit()

    # Vstavimo kontinente iz navadne tekstovne datoteke (ker imamo samo en stolpec z imenom)
    st_kontinentov = uvozi_kontinente(povezava, "miniprojekt/podatki/kontinenti.txt")

    print(f"Uvoženih je {st_kontinentov} kontinentov.")

    # Države uvozimo iz csv datoteke
    st_drzav = uvozi_drzave(povezava, "miniprojekt/podatki/drzave.csv")

    print(f"Uvoženih je {st_drzav} držav.")

    povezava.close()