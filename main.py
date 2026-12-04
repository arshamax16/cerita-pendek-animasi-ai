"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original short story (Indonesian, <= 1000 characters) to
/output/entry.txt. Stdlib only.
"""

from pathlib import Path

STORY = (
    "Setiap subuh, Pak Sastro mengecat laut. Bukan di kanvas -- di laut "
    "sungguhan. Dengan kuas sebesar dayung dan cat yang ia racik dari kunyit, "
    "arang, dan bunga telang, ia menyapu air di dermaga: Senin biru, Selasa "
    "hijau, Rabu ungu. Nelayan tertawa, tetapi mereka pulang dengan jala penuh "
    "setiap hari.\n\n"
    "'Kenapa, Kek?' tanya cucunya, Nara, suatu pagi.\n\n"
    "'Dulu nenekmu pelukis,' jawabnya. 'Katanya, laut lupa warnanya tiap "
    "malam. Ada yang harus mengingatkan.'\n\n"
    "Suatu subuh, dermaga kosong. Kuas tergeletak, cat tumpah seperti matahari "
    "pecah. Nara menangis -- lalu mengambil kuas itu. Tangannya kecil, "
    "sapuannya goyah, tetapi ia mengecat juga: garis kuning di atas air yang "
    "kelabu.\n\n"
    "Laut berkilau. Di kejauhan, seekor paus melompat, menyemburkan air yang "
    "berkilau kuning -- seolah laut akhirnya mengingat."
)

OUT = Path("/output/entry.txt")


def main() -> None:
    text = STORY
    assert text, "story must not be empty"
    assert text.strip(), "story must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"story length {len(text)} outside 1..1000"
    text.encode("utf-8")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    # Read back and re-gate what was actually written.
    written = OUT.read_text(encoding="utf-8")
    assert written == text, "written file differs from story"
    assert 1 <= len(written) <= 1000, "written length outside 1..1000"
    assert written.strip(), "written file is only whitespace"


if __name__ == "__main__":
    main()
