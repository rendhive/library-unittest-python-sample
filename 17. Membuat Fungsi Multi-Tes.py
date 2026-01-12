import unittest

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

class TestMathFunctions(unittest.TestCase):
    
    def test_add(self):
        self.assertEqual(add(3, 4), 7)
    
    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)

# Menjalankan uji
if __name__ == '__main__':
    unittest.main()
# Fungsi: Mengelompokkan tes untuk beberapa fungsi dalam satu kelas.
# Kondisi: Ketika Anda ingin menjaga pengujian terorganisir dalam satu unit logis.