import unittest

def is_even(n):
    return n % 2 == 0

class TestEvenFunction(unittest.TestCase):
    
    def test_is_even(self):
        self.assertTrue(is_even(4))
        self.assertFalse(is_even(5))
    
# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menguji fungsi untuk memeriksa angka genap.
# Kondisi: Ketika Anda ingin memverifikasi fungsi berdasarkan kriteria tertentu.