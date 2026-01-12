import unittest

class TestMathFunctions(unittest.TestCase):
    
    def tearDown(self):
        print("Cleaning up after test")

    def test_multiply(self):
        self.assertEqual(2 * 5, 10)

# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menjalankan pembersihan setelah setiap pengujian.
# Kondisi: Ketika Anda perlu menghapus atau mengatur ulang keadaan setelah pengujian.