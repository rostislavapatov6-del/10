
import sqlite3


conn = sqlite3.connect("AnimalKingdom.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Animals (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    "Назва звіра" TEXT,
    "Тип звіра" TEXT
)
""")

animals = [
    ("Лев", "Ссавець"),
    ("Крокодил", "Плазун"),
    ("Орел", "Птах"),
    ("Морська черепаха", "Плазун"),
    ("Мавпа", "Ссавець")
]

cursor.executemany("""
INSERT INTO Animals ("Назва звіра", "Тип звіра")
VALUES (?, ?)
""", animals)

cursor.execute("""
UPDATE Animals
SET "Назва звіра" = 'Сокіл'
WHERE "Назва звіра" = 'Орел'
""")

print("Звірі типу Ссавець:")
cursor.execute("""
SELECT * FROM Animals
WHERE "Тип звіра" = 'Ссавець'
""")

for animal in cursor.fetchall():
    print(animal)

print("\nВсі звірі:")
cursor.execute("SELECT * FROM Animals")

for animal in cursor.fetchall():
    print(animal)

conn.commit()

conn.close()
