# diskon_service.py
import pdb

class DiskonCalculator:
    """Menghitung harga akhir setelah diskon."""

    def hitung_diskon(self, harga_awal: float, persentase_diskon: int) -> float:
        """
        Menghitung harga final setelah diskon.
        (BUG: PPN 10% ditambahkan dua kali)

        Args:
            harga_awal (float): Harga sebelum diskon.
            persentase_diskon (int): Persentase diskon 0–100.

        Returns:
            float: Harga final SETELAH BUG diterapkan.
        """
        # Aktifkan debugger jika diperlukan:
        pdb.set_trace()

        # Hitung diskon benar
        jumlah_diskon = harga_awal * persentase_diskon / 100
        harga_setelah_diskon = harga_awal - jumlah_diskon

        # --- BUG BARU: PPN 10% dihitung dua kali ---
        ppn = harga_setelah_diskon * 0.10
        harga_akhir = harga_setelah_diskon + ppn + ppn  # BUG !!

        return harga_akhir

if __name__ == '__main__':
    calc = DiskonCalculator()
    print("Hasil:", calc.hitung_diskon(1000, 10))
