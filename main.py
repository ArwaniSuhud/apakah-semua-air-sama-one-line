"""Apakah semua air sama? -- satu baris jawaban dalam bahasa Indonesia.

Program ini menulis satu baris teks ke $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python stdlib saja, deterministik, tanpa network.
"""

import os

LINE = (
    "Tidak \u2014 hujan gratis, mineral lima ribu, "
    "air mata harganya satu patah hati; yang sama cuma basahnya."
)


MIN_LEN = 1
MAX_LEN = 140


def validate(line: str) -> None:
    """Validasi internal sesuai gate: UTF-8, 1-140 karakter, satu baris."""
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(f"panjang baris {len(line)} di luar 1-140 karakter")
    if "\n" in line or "\r" in line:
        raise ValueError("baris mengandung newline")
    if not line.strip():
        raise ValueError("baris kosong")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verifikasi ulang isi file persis sama dengan LINE.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("isi entry.txt tidak sama dengan LINE")


if __name__ == "__main__":
    main()
