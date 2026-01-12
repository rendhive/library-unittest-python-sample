import unittest

def add(a, b):
    return a + b

class TestMathFunctions(unittest.TestCase):
    
    def test_add(self):
        self.assertEqual(add(1, 2), 3)
    
# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Membuat kasus uji untuk fungsi penambahan sederhana.
# Kondisi: Ketika Anda ingin memastikan bahwa fungsi bekerja dengan benar.