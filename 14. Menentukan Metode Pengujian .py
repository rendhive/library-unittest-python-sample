import unittest

class TestCalculation(unittest.TestCase):
    
    # Menentukan urutan metode
    def test_c(self):
        self.assertTrue(True)

    def test_a(self):
        self.assertTrue(True)

    def test_b(self):
        self.assertTrue(True)

# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Mengontrol urutan eksekusi metodologi pengujian.
# Kondisi: Ketika urutan pengujian berpengaruh pada hasil.