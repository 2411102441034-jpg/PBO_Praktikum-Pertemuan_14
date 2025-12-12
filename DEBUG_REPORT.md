# DEBUG REPORT — DiskonCalculator (Bug PPN 10%)

## 1. Deskripsi Bug
Bug baru ditambahkan pada fungsi `hitung_diskon()`:

- PPN 10% dihitung **dua kali**.
- Mengakibatkan harga final naik 20% secara tidak sengaja.

Kode buggy:
```python
harga_akhir = harga_setelah_diskon + ppn + ppn
