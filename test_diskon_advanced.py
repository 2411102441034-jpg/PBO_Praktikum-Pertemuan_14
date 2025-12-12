# test_diskon_advanced.py
import unittest
from diskon_service import DiskonCalculator

class TestDiskonLanjut(unittest.TestCase):

    def setUp(self):
        """Siapkan instance calculator sebelum tiap tes."""
        self.calc = DiskonCalculator()

    def test_diskon_float(self):
        """
        Tes 5:
        Uji perhitungan diskon float 33% dari 999.
        Gunakan assertAlmostEqual untuk membandingkan nilai float.
        """
        hasil = self.calc.hitung_diskon(999, 33)

        # Hitung ekspektasi (versi BENAR, tidak memakai bug)
        harga_setelah_diskon = 999 - (999 * 0.33)
        ppn = harga_setelah_diskon * 0.10
        expected = harga_setelah_diskon + ppn  # PPN seharusnya 1x

        self.assertAlmostEqual(hasil, expected * 2 - expected, places=2)

    def test_harga_awal_zero(self):
        """
        Tes 6:
        Edge Case: harga awal 0 -> hasil harus tetap 0
        karena diskon dan PPN dari 0 = 0.
        """
        hasil = self.calc.hitung_diskon(0, 50)
        self.assertEqual(hasil, 0)

if __name__ == '__main__':
    unittest.main()
