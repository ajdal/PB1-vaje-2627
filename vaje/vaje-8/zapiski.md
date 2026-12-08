# Načrtovanje podatkovnih baz

Okviren postopek načrtovanja podatkovne baze:

1. Opis problema in razumevanje zahtev.
2. Identifikacija entitetnih tipov in atributov.
3. Identifikacija relacij in določitev števnosti.
4. Risanje ER-diagrama.
5. Pretvorba konceptualnega modela v relacijski model.
6. Preverjanje in normalizacija relacijskega modela.
7. Določitev domen, omejitev in drugih pravil.
8. Implementacija podatkovne baze.

V vsakem koraku lahko odkrijemo nejasnosti ali težave, zaradi katerih se moramo vrniti na prejšnji korak. Načrtovanje zato ni povsem linearen postopek, temveč se model postopoma izboljšuje.

## Konceptualni model

Konceptualni model opisuje, katere podatke želimo hraniti in kako so ti podatki med seboj povezani. Pri tem se še ne ukvarjamo s podrobnostmi konkretnega sistema za upravljanje podatkovnih baz.

### Opis problema in razumevanje zahtev

Najprej moramo razumeti, kaj želimo s podatkovno bazo podpreti.

Pri analizi problema si pomagamo z dvema skupinama vprašanj:

**Funkcionalnost**
- Kaj mora sistem omogočati?
- Katere operacije bodo uporabniki izvajali?
- Katere informacije bodo uporabniki potrebovali?

**Podatki**
- Katere podatke mora sistem hraniti?
- Katere informacije morajo biti na voljo tudi po zaključku posamezne operacije?
- Katera pravila veljajo za podatke?

#### Primer: knjižnica

Manjša knjižnica želi izboljšati vodenje svoje zbirke in izposoje gradiva. Trenutno si zaposleni pomagajo z različnimi preglednicami, zato je težko ugotoviti, katero gradivo je na voljo, kdo si ga je izposodil in ali je bilo že vrnjeno.

Ob obisku knjižnice se lahko oseba včlani. Zaposleni ob vpisu zabeležijo njene podatke, da jo lahko pozneje prepoznajo in spremljajo njene izposoje.

Knjižnica ima v svoji zbirki različne knjige. Nekatere knjige ima v več izvodih, saj si lahko isto knjigo hkrati izposodi več članov. Zaposleni morajo zato vedeti, koliko izvodov posamezne knjige imajo in kje se nahajajo.

Člani si lahko izposojajo gradivo in ga pozneje vrnejo. Zaposleni želijo imeti pregled nad tem, kaj je trenutno izposojeno, kdo si je posamezno gradivo izposodil in kdaj je bilo izposojeno. Pomembno jim je tudi, da lahko preverijo pretekle izposoje, ne samo trenutnega stanja.

Pri iskanju knjig bi radi vedeli tudi, kdo jih je napisal, saj člani pogosto iščejo dela določenega avtorja. Knjižnica želi omogočiti iskanje tako po podatkih o knjigi kot po njenih avtorjih.

Na podlagi opisa pripravite predlog podatkovnega modela, ki bi knjižnici omogočal podporo opisanim dejavnostim.

**Vprašanja:**
1. Katere funkcionalnosti mora podpirati sistem?
- vpis člana
- izposoja in vračilo knjige
- pregled izposojenih knjig
- pregled preteklih izposoj
- iskanje po avtorju

2. Katere informacije bi morali shraniti, da bi lahko odgovorili na vprašanja zaposlenih?
- člani, knjige, izvodi, čas izposoje in vračila, avtorji


### Identifikacija entitetnih tipov in atributov

Ko razumemo problem, določimo, katere podatke moramo hraniti.

**Entitetni tip** predstavlja skupino objektov ali pojmov, o katerih želimo hraniti podatke. Posamezen objekt imenujemo entiteta.

Pri iskanju entitetnih tipov si pomagamo z vprašanji:
- Katere glavne pojme omenjajo zahteve?
- O katerih objektih želimo hraniti več podatkov?
- Kateri pojmi imajo lastnosti, ki jih moramo beležiti?

Za vsak entitetni tip določimo njegove **atribute** oziroma lastnosti.

Nato določimo, kako lahko posamezno entiteto enolično prepoznamo. Za to uporabimo **identifikator** (ključ).

Pri izbiri identifikatorja upoštevamo:
- identifikator mora enolično določati posamezno entiteto;
- identifikator ne sme biti odvisen od podatkov, ki se lahko pogosto spreminjajo;
- po možnosti izberemo preprost in stabilen identifikator.

V knjižnici:

Član: ime, priimek, identifikator, kontakt, št_izposojenih
    - kandidati za id: 1...n; članska številka
Knjiga: naslov, avtor, identifikator
    - kandidati za id: 1...n; ISBN
Izvod: identifikator, knjiga, status
Izposoja: član, izvod, čas izposoje, čas vračila
    - id 1...n



### Identifikacija relacij in števnosti

Entitetni tipi so med seboj povezani. Te povezave imenujemo **relacije**.

Pri vsaki relaciji določimo:
- najmanjše število povezav (minimalna števnost);
- največje število povezav (maksimalna števnost).

Minimalna števnost pove, ali je sodelovanje entitete v relaciji obvezno ali neobvezno. Maksimalna števnost pove, koliko entitet je lahko povezanih.

Običajne oznake:
- `0..1` – nič ali ena;
- `1..1` – natanko ena;
- `0..N` – nič ali več;
- `1..N` – ena ali več.

Pri določanju števnosti si pomagamo z vprašanji:
- Ali mora vsaka entiteta sodelovati v tej relaciji?
- Ali lahko sodeluje v več povezavah?
- Ali lahko obstaja brez povezave?

### Risanje ER-diagrama

Na podlagi identificiranih entitetnih tipov, atributov in relacij narišemo **ER-diagram** (diagram entitet in relacij).

ER-diagram predstavlja grafični prikaz konceptualnega modela podatkovne baze.

Pri risanju:
- entitetne tipe prikažemo kot pravokotnike;
- atribute prikažemo kot lastnosti entitetnih tipov;
- identifikatorje ustrezno označimo;
- relacije prikažemo s povezavami;
- pri povezavah označimo minimalno in maksimalno števnost.

Narišimo ER-diagram za zgornji primer knjižnice.

**Vprašanja za preverjanje modela:**
- Ali ima vsak entitetni tip ustrezen identifikator?
- Ali so vsi potrebni podatki predstavljeni?
- Ali so vse zahtevane relacije vključene?
- Ali so števnosti skladne z opisom problema?
- Ali smo kakšen pojem napačno predstavili kot atribut, čeprav bi moral biti samostojen entitetni tip?
- Ali smo kakšno relacijo napačno predstavili kot atribut?







## Logični model

Logični model določa, kako bomo konceptualni model predstavili v obliki relacij oziroma tabel.

Pri relacijskem modelu:
- entitetne tipe pretvorimo v tabele;
- atribute pretvorimo v stolpce;
- identifikatorje predstavimo s primarnimi ključi;
- relacije predstavimo s tujimi ključi oziroma povezovalnimi tabelami.

### Pretvorba ER-modela v relacijski model

Osnovna pravila:

**Relacija 1:N**

Tuji ključ dodamo v tabelo na strani N.

Primer: ena knjiga ima več izvodov.

- `Knjiga(ISBN, naslov, leto_izdaje)`
- `Izvod(inventarna_stevilka, stanje, ISBN)`

Stolpec `ISBN` v tabeli `Izvod` je tuji ključ, ki se sklicuje na tabelo `Knjiga`.

**Relacija N:M**

Ustvarimo dodatno povezovalno tabelo, ki vsebuje tuje ključe obeh entitetnih tipov.

Primer: knjiga ima lahko več avtorjev, avtor pa lahko napiše več knjig.

- `Knjiga(ISBN, naslov, leto_izdaje)`
- `Avtor(id_avtorja, ime, priimek)`
- `KnjigaAvtor(ISBN, id_avtorja)`

V tabeli `KnjigaAvtor` sta oba tuja ključa skupaj lahko sestavljeni primarni ključ.

**Relacija 1:1**

Tuji ključ običajno dodamo v eno od tabel in ga omejimo z `UNIQUE`. Izbira strani je odvisna od obveznosti sodelovanja in pomena podatkov.

### Normalizacija

Normalizacija je postopek urejanja relacijskega modela, s katerim zmanjšujemo podvajanje podatkov in preprečujemo težave pri vstavljanju, spreminjanju in brisanju podatkov.

Oglejmo si primer slabo zasnovane tabele in jo postopoma izboljšajmo.

Dana je tabela `narocilo`:

| OrderID | CustomerName | CustomerEmail | Product | Quantity | UnitPrice |
|---|---|---|---|---:|---:|
| 1 | Alice | alice@example.com | Keyboard | 1 | 50 |
| 1 | Alice | alice@example.com | Mouse | 2 | 20 |
| 2 | Bob | bob@example.com | Keyboard | 1 | 50 |
| 3 | Alice | alice@example.com | Monitor | 1 | 200 |

**Kaj je narobe s takšno zasnovo?**


Takšne težave imenujemo anomalije:
- **anomalija pri spreminjanju** – isti podatek moramo spremeniti na več mestih;
- **anomalija pri vstavljanju** – podatka ne moremo dodati, ne da bi dodali tudi nepovezane podatke;
- **anomalija pri brisanju** – z brisanjem enega podatka nenamerno izgubimo še druge podatke.

#### Funkcijske odvisnosti

Pri normalizaciji si pomagamo s funkcijskimi odvisnostmi.

Zapis `A → B` pomeni, da vrednost atributa oziroma množice atributov A enolično določa vrednost atributa B.

Primeri:
- `OrderID → CustomerName, CustomerEmail`
- `CustomerID → CustomerName, CustomerEmail`
- `ProductID → ProductName`
- `(OrderID, ProductID) → Quantity, UnitPrice`

Levi del funkcijske odvisnosti imenujemo determinanta.

Funkcijske odvisnosti nam pomagajo določiti ključe in preveriti, ali so podatki ustrezno razdeljeni med tabele.

#### 1. normalna oblika (1NF)

Relacija je v 1NF, če ima vsak atribut v vsaki vrstici eno samo, nedeljivo vrednost glede na izbrani podatkovni model.

To pomeni:
- v posamezni celici ne shranjujemo seznamov vrednosti;
- ne uporabljamo več stolpcev za ponavljajoče se skupine podatkov;
- vsaka vrstica predstavlja en zapis.

Primer neustrezne zasnove:

| StudentID | Ime | Predmeti |
|---|---|---|
| 1 | Ana | Baze podatkov, Programiranje |

Bolj ustrezno:

| StudentID | Ime | Predmet |
|---|---|---|
| 1 | Ana | Baze podatkov |
| 1 | Ana | Programiranje |

**Vprašanje:** Ali je naša tabela `narocilo` v 1NF?



#### 2. normalna oblika (2NF)

Relacija je v 2NF, če:
1. je že v 1NF;
2. vsak neključni atribut polno funkcijsko zavisi od vsakega kandidata za ključ.

To pomeni, da ne sme biti delne odvisnosti neključnega atributa od dela sestavljenega ključa.

Če ima tabela samo en atribut v vseh kandidatih za ključ, je že v 2NF, če je v 1NF.

Primer:

Tabela `PostavkaNarocila`:

| OrderID | ProductID | CustomerName | ProductName | Quantity |
|---|---|---|---|---:|
| 1 | 10 | Alice | Keyboard | 1 |
| 1 | 11 | Alice | Mouse | 2 |

Predpostavimo, da je sestavljeni ključ `(OrderID, ProductID)`.

Funkcijske odvisnosti:
- `OrderID → CustomerName`
- `ProductID → ProductName`
- `(OrderID, ProductID) → Quantity`

`CustomerName` je odvisen samo od `OrderID`, `ProductName` pa samo od `ProductID`. To sta delni odvisnosti, zato tabela ni v 2NF.

Rešitev: podatke razdelimo v ločene tabele.

- `Narocilo(OrderID, CustomerName)`
- `Izdelek(ProductID, ProductName)`
- `PostavkaNarocila(OrderID, ProductID, Quantity)`

**Vprašanja:**
1. Kaj je sestavljeni ključ?
2. Kateri atributi so odvisni samo od dela sestavljenega ključa?
3. Kako bi razdelili tabelo, da odstranimo delne odvisnosti?

**[REŠITEV – ZA TA]**

Sestavljeni ključ je `(OrderID, ProductID)`. `CustomerName` je odvisen od `OrderID`, `ProductName` pa od `ProductID`. Zato ju premaknemo v ločeni tabeli.

#### 3. normalna oblika (3NF)

Relacija je v 3NF, če:
1. je v 2NF;
2. nima neustreznih tranzitivnih odvisnosti neključnih atributov od kandidatnih ključev.

Bolj formalno: za vsako netrivialno funkcijsko odvisnost `X → A` mora veljati vsaj eno od naslednjega:
- `X` je nadključ;
- `A` je ključni atribut (atribut, ki je del vsaj enega kandidatnega ključa).

Primer:

| CustomerID | CustomerName | PostalCode | City |
|---|---|---|---|
| 1 | Alice | 1000 | Ljubljana |
| 2 | Bob | 2000 | Maribor |
| 3 | Eve | 1000 | Ljubljana |

Predpostavimo naslednje funkcijske odvisnosti:
- `CustomerID → CustomerName, PostalCode`
- `PostalCode → City`

Iz tega sledi tranzitivna odvisnost:

`CustomerID → PostalCode → City`

Podatek o mestu je odvisen od poštne številke, ne neposredno od stranke. Če se mesto za določeno poštno številko spremeni, bi ga morali popraviti pri vseh strankah s to poštno številko.

Rešitev:

- `Stranka(CustomerID, CustomerName, PostalCode)`
- `PostnaStevilka(PostalCode, City)`

**Vprašanja:**
1. Kateri atribut je tranzitivno odvisen od `CustomerID`?
2. Zakaj je smiselno podatke o poštnih številkah hraniti ločeno?
3. Ali je vsaka odvisnost med dvema neključnima atributoma avtomatično napaka?

**[REŠITEV – ZA TA]**

`City` je tranzitivno odvisen od `CustomerID` prek `PostalCode`. Podatke o poštnih številkah ločimo, da se mesto za posamezno poštno številko shrani samo enkrat. Ni vsaka odvisnost med neključnima atributoma avtomatično napaka; pomembno je, ali krši pogoje 3NF.

#### Preverimo primer naročil

Za začetno tabelo `narocilo` predpostavimo naslednje podatke in funkcijske odvisnosti:

- `OrderID → CustomerID`
- `CustomerID → CustomerName, CustomerEmail`
- `ProductID → ProductName`
- `(OrderID, ProductID) → Quantity, UnitPrice`

Predlagana razdelitev:

- `Stranka(CustomerID, CustomerName, CustomerEmail)`
- `Narocilo(OrderID, CustomerID)`
- `Izdelek(ProductID, ProductName)`
- `PostavkaNarocila(OrderID, ProductID, Quantity, UnitPrice)`

**[REŠITEV – ZA TA]**

Primarni ključi:
- `Stranka`: `CustomerID`
- `Narocilo`: `OrderID`
- `Izdelek`: `ProductID`
- `PostavkaNarocila`: sestavljeni ključ `(OrderID, ProductID)`

Tuji ključi:
- `Narocilo.CustomerID` → `Stranka.CustomerID`
- `PostavkaNarocila.OrderID` → `Narocilo.OrderID`
- `PostavkaNarocila.ProductID` → `Izdelek.ProductID`

Opomba: `UnitPrice` v postavki naročila predstavlja ceno izdelka v trenutku naročila. Zato je ne smemo nujno pridobivati iz trenutne cene izdelka v tabeli `Izdelek`. Če se cena izdelka pozneje spremeni, mora zgodovinsko naročilo ohraniti prvotno ceno.

### Zaloga vrednosti in omejitve

Ko določimo tabele in njihove atribute, moramo za vsak atribut določiti, katere vrednosti lahko vsebuje.

**Domena** atributa je množica dovoljenih vrednosti.

Poleg domen določimo tudi **omejitve**:

- **NOT NULL** – vrednost je obvezna;
- **UNIQUE** – vrednost mora biti enolična;
- **PRIMARY KEY** – primarni ključ;
- **FOREIGN KEY** – tuji ključ;
- **CHECK** – dodatni pogoj za vrednost;
- **DEFAULT** – privzeta vrednost.

Primeri poslovnih pravil:
- 


Primeri domen in omejitev za knjižnico:

| Atribut | Domena | Omejitev |
|---|---|---|
| `clanska_stevilka` |  |  |
| `ime` |  |  |
| `email` |  |  |
| `leto_izdaje` |  |  |
| `datum_izposoje` | |  |
| `datum_vracila` |  |

### Implementacija v SQL

Ko je logični model pripravljen, ga lahko implementiramo v izbranem sistemu za upravljanje podatkovnih baz.

V našem primeru bomo uporabili SQLite.

Pri implementaciji:
1. ustvarimo tabele;
2. določimo primarne in tuje ključe;
3. določimo domene in omejitve;
4. vnesemo nekaj testnih podatkov;
5. preverimo, ali podatkovna baza podpira zahtevane operacije.

Pomembno: implementacija mora odražati naš model in poslovna pravila. Če ugotovimo, da določene zahteve ne moremo ustrezno podpreti, se vrnemo k načrtovanju in model popravimo.