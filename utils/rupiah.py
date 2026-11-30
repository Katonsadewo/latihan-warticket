import re


def ke_angka(teks: str) -> int:
    """'Rp2.500.000' -> 2500000"""
    return int(re.sub(r"\D", "", teks))


def ke_rupiah(angka: int) -> str:
    """2500000 -> 'Rp2.500.000'"""
    return "Rp" + f"{angka:,}".replace(",", ".")