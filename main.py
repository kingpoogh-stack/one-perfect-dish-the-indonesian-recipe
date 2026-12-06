#!/usr/bin/env python3
"""Soto Ayam Lamongan — one concrete Indonesian recipe.

Writes the recipe as UTF-8 text to /output/entry.txt
(or $OUTPUT_PATH when set, for local testing).
Standard library only, no network, no dependencies.
"""

import os

RECIPE = """SOTO AYAM LAMONGAN

Bahan: 1 ekor ayam kampung (1 kg); 2 L air; 3 sdm minyak; 50 g soun, rendam; 100 g tauge; 2 telur rebus; daun bawang dan seledri iris, bawang goreng; 2 jeruk nipis; sambal; 50 g kerupuk udang, tumbuk koya.

Bumbu halus: 6 siung bawang putih, 8 siung bawang merah, 4 cm kunyit, 3 cm jahe, 1 sdt ketumbar, 1/2 sdt merica, 3 butir kemiri. Aromatik: 2 serai dan 4 cm lengkuas, memarkan; 3 lembar daun jeruk; 2 lembar daun salam.

Cara: 1) Rebus ayam, api sedang, 30 menit sampai empuk; angkat, suwir. 2) Tumis bumbu halus, api sedang, 5 menit sampai harum; masukkan serai, lengkuas, daun jeruk, daun salam. 3) Tuang bumbu ke kaldu, didihkan api kecil 15 menit; bumbui 1 sdt garam, 1 sdt gula, koreksi rasa. 4) Tata soun, tauge, ayam suwir, telur belah dua di mangkuk; siram kuah panas, taburi daun bawang, seledri, bawang goreng, koya. Sajikan dengan jeruk nipis dan sambal.

Kuahnya kuning keemasan, harum serai dan kunyit, gurih segar; koya lumer membuat kuah makin kaya."""


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
