import unittest

class TestMathFunctions(unittest.TestCase):
    
    @unittest.expectedFailure
    def test_expected_failure(self):
        self.assertEqual(1, 2)  # Ini akan gagal
    
# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menggunakan decorator untuk menandai pengujian yang diharapkan akan gagal.
# Kondisi: Ketika Anda ingin memverifikasi bahwa suatu tes saat ini gagal.