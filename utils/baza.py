# baza.py - pravi malu SQLite bazu restorana (pokreni jednom: python baza.py)
import sqlite3


def napravi_bazu(putanja="restoran.db"):
    veza = sqlite3.connect(putanja)
    kursor = veza.cursor()

    # brišemo stare tabele da skripta može da se pokrene više puta
    kursor.execute("DROP TABLE IF EXISTS receipts")
    kursor.execute("DROP TABLE IF EXISTS waiters")

    # receipts = računi, waiters = ko je služio koji račun
    kursor.execute(
        "CREATE TABLE receipts (receipt_id INTEGER PRIMARY KEY, "
        "customer_name TEXT, price REAL, tip REAL)"
    )
    kursor.execute("CREATE TABLE waiters (receipt_id INTEGER, waiter_name TEXT)")

    racuni = [
        (1, "Alan Payne", 12.06, 1.20),
        (2, "Alex Mason", 23.86, 0.24),
        (3, "Woodrow Wilson", 53.43, 5.43),
        (4, "Margaret James", 21.11, 1.00),
    ]
    konobari = [
        (1, "Corey Johnson"),
        (2, "Michael Watts"),
        (3, "Michael Watts"),
        (4, "Margaret James"),
    ]
    kursor.executemany("INSERT INTO receipts VALUES (?, ?, ?, ?)", racuni)
    kursor.executemany("INSERT INTO waiters VALUES (?, ?)", konobari)

    veza.commit()
    veza.close()


if __name__ == "__main__":
    napravi_bazu()
    print("Baza restoran.db je napravljena.")