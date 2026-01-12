import unittest

class TestBooleanFunctions(unittest.TestCase):
    
    def test_true_false(self):
        self.assertTrue(1 < 2)
        self.assertFalse(1 > 2)
    
# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Memeriksa kondisi boolean menggunakan assertTrue dan assertFalse.
# Kondisi: Ketika Anda ingin memeriksa dan memverifikasi kondisi nilai boolean.