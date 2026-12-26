from db import get_conn

def get_stock() -> list[dict]:
    """Ambil daftar barang warung beserta stok dan harga satuan (Rupiah)."""
    rows = get_conn().execute("SELECT name, stock, price FROM items").fetchall()
    return [dict(r) for r in rows]