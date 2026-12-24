r"""Even-Square Sum — entri make.fun first-to-pass (python3 -P -s main.py).

Membaca satu-satunya berkas /input/<id>.in, menjumlahkan KUADRAT semua
bilangan genap di dalamnya secara persis dengan aritmetika big-int Python,
lalu menulis hasilnya sebagai satu baris desimal + b"\n" ke /output/<id>.out
dengan <id> yang sama.

Kegenapan tiap token ditentukan dari digit desimal TERAKHIR token byte
mentahnya (anggota b"02468"); sah juga untuk token negatif seperti b"-13",
karena tanda tidak mengubah parity. Token ganjil tidak pernah di-parse ke
int, sehingga token berdigit banyak yang ganjil lolos tanpa konversi
big-int. Token dipisah whitespace apa pun via bytes.split() (LF hilang pun
diterima). Tidak ada cetakan ke stdout.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"
EVEN_LAST_DIGITS = frozenset(b"02468")


def solve(data: bytes) -> int:
    """Jumlahkan kuadrat semua bilangan genap dalam data (token hasil split whitespace)."""
    total = 0
    for token in data.split():
        if token[-1] in EVEN_LAST_DIGITS:  # parity digit terakhir; token ganjil tak di-parse
            value = int(token)  # big-int Python: persis, token hingga 1.000 digit
            total += value * value
    return total


def main() -> None:
    in_files = [n for n in os.listdir(INPUT_DIR) if n.endswith(".in")]
    if not in_files:
        raise SystemExit(f"error: tidak ada berkas *.in di {INPUT_DIR}/ — grader harus menaruh tepat satu")
    (in_name,) = in_files

    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()

    total = solve(data)

    out_name = in_name[:-3] + ".out"  # <id>.in -> <id>.out, <id> tetap sama
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, out_name), "wb") as f:
        f.write(b"%d\n" % total)


if __name__ == "__main__":
    main()
