from model import Drzava, Kontinent

def izpisi_vecje():
    min_velikost = int(input("Izberi spodnjo mejo velikosti: "))
    velike = Drzava.velike_drzave(min_velikost)
    for drzava in velike:
        print(f"- {drzava.ime} ({drzava.povrsina})")

def drzave_kontinenta():
    kontinenti = Kontinent.vsi_kontinenti()
    print("Izberi zaporedno steviko kontinenta:")
    for i, kontinent in enumerate(kontinenti, 1):
        # enumerate vsakemu elementu pripne zaporedno stevilko. Vsilimo mu, da zacne steti z 1
        print(f"{i} {kontinent.ime}")

    vnos = int(input("")) # uporabnik izbere stevilko, indeks je za 1 manjsi
    drzave_na_izbranem = kontinenti[vnos-1].drzave()
    for drzava in drzave_na_izbranem:
        print(f"- {drzava.ime}")
    

def zazeni():
    while True:
        print("Mozne akcije:\n1) drzave na kontinentu\n2) velike drzave\n3) zakljuci")
        vnos = input("Kaj želiš početi?")
        if vnos == "1":
            drzave_kontinenta()
        elif vnos == "2":
            izpisi_vecje()
        elif vnos == "3":
            print("Adios amigo!")
            break
        input("Pritisni tipko Enter, da nadaljujes.")


if __name__ == "__main__":
    zazeni()
