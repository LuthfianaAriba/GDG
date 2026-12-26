from db import get_conn, init_db

init_db()
conn = get_conn()
conn.executemany(
    "INSERT INTO items(name, stock, price) VALUES (?,?,?)",
    [
        ("Beras 5kg", 4, 68000),
        ("Minyak goreng 1L", 12, 18000),
        ("Gula 1kg", 3, 17000),
        ("Mi instan", 40, 3500),
        ("Telur 1kg", 2, 28000),
    ],
)
conn.commit()
print("Seed selesai")