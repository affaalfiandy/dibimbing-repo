import csv
from collections import defaultdict


def load(path="data/sales.csv"):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def revenue_per_product(rows):
    total = defaultdict(int)
    for r in rows:
        total[r["product"]] += int(r["qty"]) * int(r["price"])
    return dict(total)


def total_revenue(rows):
    return sum(int(r["qty"]) * int(r["price"]) for r in rows)


def nama_saya_affa():
    print("HALO NAmA SAYA AFFA")

def calculate_mbg():
    print("MBG OKE")


if __name__ == "__main__":
    rows = load()
    print("Pendapatan per produk:")
    for product, value in sorted(revenue_per_product(rows).items()):
        print(f"- {product}: Rp{value:,}")
    print(f"Total pendapatan: Rp{total_revenue(rows):,}")
