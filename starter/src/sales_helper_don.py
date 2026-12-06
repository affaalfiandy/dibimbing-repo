"""Helper analisis penjualan sederhana (kontribusi Don Ridwan).

Melengkapi ``analysis.py`` dengan beberapa fungsi ringkasan:
pendapatan harian, produk terlaris, dan ringkasan statistik per produk.
Hanya memakai library bawaan Python, sama seperti ``analysis.py``.

Cara menjalankan (dari folder ``starter``)::

    python src/sales_helper_don.py
"""

import csv
from collections import defaultdict


def load_sales(path="data/sales.csv"):
    """Baca data penjualan dari CSV dan ubah qty & price menjadi int.

    Args:
        path (str): Lokasi file CSV dengan kolom date, product, qty, price.

    Returns:
        list[dict]: Satu dict per baris, dengan tambahan kolom ``revenue``
        (qty x price).
    """
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            qty, price = int(r["qty"]), int(r["price"])
            rows.append({
                "date": r["date"],
                "product": r["product"],
                "qty": qty,
                "price": price,
                "revenue": qty * price,
            })
    return rows


def revenue_per_day(rows):
    """Hitung total pendapatan untuk setiap tanggal.

    Args:
        rows (list[dict]): Hasil dari ``load_sales``.

    Returns:
        dict: ``{tanggal: total_pendapatan}``, urut berdasarkan tanggal.
    """
    total = defaultdict(int)
    for r in rows:
        total[r["date"]] += r["revenue"]
    return dict(sorted(total.items()))


def top_products(rows, n=3, by="qty"):
    """Ambil n produk teratas berdasarkan jumlah terjual atau pendapatan.

    Args:
        rows (list[dict]): Hasil dari ``load_sales``.
        n (int): Banyaknya produk yang ditampilkan.
        by (str): ``"qty"`` atau ``"revenue"``.

    Returns:
        list[tuple]: ``[(produk, nilai), ...]`` urut dari yang terbesar.
    """
    if by not in ("qty", "revenue"):
        raise ValueError("Parameter 'by' harus 'qty' atau 'revenue'")
    total = defaultdict(int)
    for r in rows:
        total[r["product"]] += r[by]
    return sorted(total.items(), key=lambda kv: kv[1], reverse=True)[:n]


def product_summary(rows):
    """Ringkasan statistik per produk.

    Args:
        rows (list[dict]): Hasil dari ``load_sales``.

    Returns:
        dict: ``{produk: {"transaksi", "total_qty", "rata_qty", "total_revenue",
        "share_revenue_%"}}``.
    """
    grand_total = sum(r["revenue"] for r in rows) or 1
    summary = {}
    for r in rows:
        s = summary.setdefault(r["product"], {"transaksi": 0, "total_qty": 0, "total_revenue": 0})
        s["transaksi"] += 1
        s["total_qty"] += r["qty"]
        s["total_revenue"] += r["revenue"]
    for s in summary.values():
        s["rata_qty"] = round(s["total_qty"] / s["transaksi"], 2)
        s["share_revenue_%"] = round(100 * s["total_revenue"] / grand_total, 1)
    return summary


if __name__ == "__main__":
    data = load_sales()

    print("Pendapatan per hari:")
    for day, value in revenue_per_day(data).items():
        print(f"- {day}: Rp{value:,}")

    print("\nProduk terlaris (qty):")
    for product, qty in top_products(data, by="qty"):
        print(f"- {product}: {qty} pcs")

    print("\nRingkasan per produk:")
    for product, s in product_summary(data).items():
        print(f"- {product}: {s['transaksi']} transaksi, rata-rata {s['rata_qty']} pcs, "
              f"Rp{s['total_revenue']:,} ({s['share_revenue_%']}% dari total)")
