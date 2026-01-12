import unittest

class TestMathFunctions(unittest.TestCase):
    
    def setUp(self):
        self.a = 10
        self.b = 5

    def test_add(self):
        self.assertEqual(self.a + self.b, 15)
    
# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menggunakan metode setUp untuk inisialisasi nilai sebelum setiap pengujian.
# Kondisi: Ketika Anda memiliki kode yang perlu diulang sebelum setiap kasus uji.