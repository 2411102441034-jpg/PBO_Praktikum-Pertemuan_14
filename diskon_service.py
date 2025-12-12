# diskon_service.py
import pdb

class DiskonCalculator:
    """Menghitung harga akhir setelah diskon."""

    def hitung_diskon(self, harga_awal: float, persentase_diskon: int) -> float:
        """
        Menghitung harga final setelah diskon.

        Args:
            harga_awal (float): Harga sebelum diskon.
            persentase_diskon (int): Persentase diskon (0–100).

        Returns:
            float: Harga setelah diskon.
        """

        # Aktifkan untuk debugging
        pdb.set_trace()

        # --- BUG DISENGAJA (sebelum perbaikan) ---
        # jumlah_diskon = harga_awal * persentase_diskon

        # --- PERBAIKAN ---
        jumlah_diskon = harga_awal * persentase_diskon / 100

        # Validasi diskon negatif
        if persentase_diskon < 0:
            return harga_awal

        harga_akhir = harga_awal - jumlah_diskon
        return harga_akhir


# --- Uji Coba Manual ---
if __name__ == '__main__':
    calc = DiskonCalculator()

    # Input: 1000 - 10%. Expected: 900.0
    hasil = calc.hitung_diskon(1000, 10)
    print(f"Hasil: {hasil}")
