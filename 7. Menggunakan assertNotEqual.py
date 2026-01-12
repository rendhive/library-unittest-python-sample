import unittest

class TestMathFunctions(unittest.TestCase):
    
    def test_not_equal(self):
        self.assertNotEqual(2 * 2, 5)
    
# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menggunakan assertNotEqual untuk memeriksa bahwa dua nilai tidak sama.
# Kondisi: Ketika Anda ingin memverifikasi bahwa hasil tidak sama dengan nilai lain.