#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse -- Make Fun entry.

Formula juara yang dipakai:
- Alasan nyaris masuk akal: membaca pesan di shower itu situasi nyata
  yang semua orang pernah alami, jadi pembaca langsung mengangguk.
- Dialog: kutipan 'replied' dan '??' memberi dua suara kecil di dalam
  satu kalimat, membuat adegannya hidup tanpa perlu kalimat kedua.
- Eskalasi: baca di shower -> menjawab keras-keras semenit penuh ->
  otak mengarsipkannya sebagai sudah dibalas. Setiap klausa menaikkan
  taruhannya selangkah.
- Punch terakhir: '??' yang tiba enam hari kemudian. Angka spesifik
  "six days" dan tanda tanya ganda itu menutup kalimat dengan bukti
  bahwa pengirimnya sudah lama menunggu.
- Nol em-dash: alurnya mengalir dengan koma dan "and", bersih dan cepat.
- Bukan stok tidur/wifi: tidak ada "ketiduran", tidak ada "wifi mati",
  tidak ada "HP mati" -- alasan klise yang dipakai ribuan entri lain.
  Ini kegagalan ingatan yang spesifik, memalukan, dan jujur.
"""

import os

ENTRY = (
    "I didn't reply because I read it in the shower, answered you out "
    "loud for a full minute, and my brain filed it under 'replied' until "
    "your '??' arrived six days later."
)


def validate(text: str) -> None:
    """Gate bounty: UTF-8, 1-240 karakter, satu kalimat, satu baris."""
    assert 1 <= len(text) <= 240, f"panjang {len(text)} di luar 1-240"
    assert "\n" not in text and "\r" not in text, "harus satu baris"
    # Satu kalimat: hanya satu tanda akhir kalimat di ujung teks.
    # '??' di dalam kutip adalah dialog, bukan akhir kalimat -- ia
    # diikuti tanda kutip, bukan spasi, jadi pemeriksaan pemisah
    # ". " / "! " / "? " di bawah tidak salah menganggapnya terminator.
    assert text.endswith("."), "kalimat harus diakhiri titik"
    body = text[:-1]
    for sep in (". ", "! ", "? "):
        assert sep not in body, f"ditemukan pemisah kalimat {sep!r}"
    # '??' harus tetap berada di dalam kutip, bukan terminator bebas.
    assert "'??'" in text, "dialog '??' hilang"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Tulis LANGSUNG ke entry.txt (tanpa tempfile/mkstemp/os.replace)
    # lalu chmod 0o644 eksplisit supaya grader bisa membacanya.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
