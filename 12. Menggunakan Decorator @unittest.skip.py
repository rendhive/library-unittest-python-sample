import unittest

class TestMathFunctions(unittest.TestCase):
    
    @unittest.skip("Testing skipped for demonstration")
    def test_skipped(self):
        self.assertTrue(False)
    
# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Menggunakan decorator untuk melewatkan tes tertentu.
# Kondisi: Ketika Anda ingin melewati pengujian yang tidak relevan saat ini.