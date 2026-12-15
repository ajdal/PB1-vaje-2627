import sqlite3

conn = sqlite3.connect("vaje/vaje-9/filmi.sqlite")

poizvedba = "SELECT * FROM film WHERE leto > 2010"
rez = conn.execute(poizvedba)
for podatek in rez:
    print(podatek)

print(conn.execute(poizvedba).fetchone())

conn = sqlite3.connect("svet.sqlite")
conn.execute("DROP TABLE IF EXISTS drzava")
poizvedba = """
CREATE TABLE drzava (
    id INTEGER PRIMARY KEY,
    ime TEXT UNIQUE NOT NULL
)
"""
conn.execute(poizvedba)
conn.execute("INSERT INTO drzava(ime) VALUES ('Slovenia')")
conn.commit()